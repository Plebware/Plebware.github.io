#!/usr/bin/env python3
"""Audit sitemap generation, baseurl handling, landing-page coverage and crawler discovery."""

from __future__ import annotations

import base64
import concurrent.futures
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

API = "https://api.github.com"
ORIGIN = "https://plebware.github.io"
SITES = {
    "Plebware/Plebware.github.io": "",
    "Plebware/otto": "/otto",
    "Plebware/PlebMachine": "/PlebMachine",
    "Plebware/PlebCircle": "/PlebCircle",
    "Plebware/juelz-plebcore": "/juelz-plebcore",
}
SITEMAP_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
TOKEN = None


def request(url: str):
    headers = {"User-Agent": "PlebWare-Sitemap-Audit/1.0"}
    if TOKEN and url.startswith(API):
        headers["Authorization"] = f"Bearer {TOKEN}"
        headers["Accept"] = "application/vnd.github+json"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as response:
        return response.read(), response.status, response.headers.get("Content-Type", "")


def github_json(url: str):
    data, _, _ = request(url)
    return json.loads(data.decode("utf-8"))


def config_value(config: str, key: str) -> str:
    match = re.search(rf"(?m)^{re.escape(key)}:\s*['\"]?([^'\"]*)['\"]?\s*$", config)
    if not match:
        raise RuntimeError(f"Could not read {key}: from _config.yml")
    return match.group(1).strip()


def page_url(path: str, baseurl: str, content: str) -> str:
    front = re.match(r"(?s)^---\s*\n(.*?)\n---", content)
    if front:
        permalink = re.search(r"(?m)^permalink:[ \t]*['\"]?([^'\"\r\n]+)['\"]?[ \t]*$", front.group(1))
        if permalink:
            route = permalink.group(1).strip()
            if not route.startswith("/"):
                route = "/" + route
            return ORIGIN + baseurl + route if not route.startswith(baseurl + "/") else ORIGIN + route
    if path == "index.md":
        route = "/"
    else:
        route = "/" + path[:-len("index.md")].rstrip("/") + "/"
    return ORIGIN + baseurl + route


def expected_indexes(repo: str, baseurl: str):
    tree = github_json(f"{API}/repos/{repo}/git/trees/HEAD?recursive=1").get("tree", [])
    paths = [item["path"] for item in tree if item.get("type") == "blob" and (item["path"].endswith("/index.md") or item["path"] == "index.md")]
    expected = set()
    for path in paths:
        raw = github_json(f"{API}/repos/{repo}/contents/{urllib.parse.quote(path)}")
        content = base64.b64decode(raw["content"]).decode("utf-8")
        front = re.match(r"(?s)^---\s*\n(.*?)\n---", content)
        if front and re.search(r"(?m)^sitemap:\s*false\s*$", front.group(1), re.I):
            continue
        expected.add(page_url(path, baseurl, content))
    return expected


def check_live_page(url: str):
    try:
        _, status, content_type = request(url)
        if status != 200 or "html" not in content_type.lower():
            return f"FAIL page {url}: HTTP {status}, content-type={content_type}"
    except Exception as exc:
        return f"FAIL page {url}: {exc}"
    return None


def audit_site(repo: str, expected_baseurl: str):
    print(f"\n== {repo} ==")
    config_data = github_json(f"{API}/repos/{repo}/contents/_config.yml")
    config = base64.b64decode(config_data["content"]).decode("utf-8")
    if not re.search(r"(?m)^\s*-\s*jekyll-sitemap\s*$", config):
        raise RuntimeError(f"{repo}: jekyll-sitemap is not enabled in _config.yml")
    site_url = config_value(config, "url").rstrip("/")
    baseurl = config_value(config, "baseurl").rstrip("/")
    if site_url != ORIGIN:
        raise RuntimeError(f"{repo}: url is {site_url!r}, expected {ORIGIN!r}")
    if baseurl != expected_baseurl:
        raise RuntimeError(f"{repo}: baseurl is {baseurl!r}, expected {expected_baseurl!r}")

    sitemap_url = f"{ORIGIN}{baseurl}/sitemap.xml"
    data, status, content_type = request(sitemap_url)
    if status != 200:
        raise RuntimeError(f"{repo}: sitemap returned HTTP {status}")
    if "html" in content_type.lower():
        raise RuntimeError(f"{repo}: sitemap returned HTML instead of XML ({content_type})")
    root = ET.fromstring(data)
    if root.tag != "{http://www.sitemaps.org/schemas/sitemap/0.9}urlset":
        raise RuntimeError(f"{repo}: expected a sitemap urlset document")
    locs = {
        node.text.strip()
        for node in root.findall(".//sm:loc", SITEMAP_NS)
        if node.text and node.text.strip()
    }
    if not locs:
        raise RuntimeError(f"{repo}: sitemap contains no <loc> entries")

    prefix = ORIGIN + baseurl
    wrong_origin = sorted(url for url in locs if not url.startswith(prefix + "/") and url != prefix + "/")
    if baseurl:
        duplicate_prefix = sorted(url for url in locs if urllib.parse.urlparse(url).path.startswith(baseurl + baseurl + "/"))
        if duplicate_prefix:
            raise RuntimeError(f"{repo}: baseurl appears twice in sitemap URLs; examples: {duplicate_prefix[:5]}")
    if wrong_origin:
        raise RuntimeError(f"{repo}: sitemap contains URLs outside configured baseurl; examples: {wrong_origin[:5]}")

    expected = expected_indexes(repo, baseurl)
    missing = sorted(expected - locs)
    if missing:
        raise RuntimeError(f"{repo}: {len(missing)} index page(s) missing from sitemap; examples: {missing[:12]}")

    # Verify that every indexed landing page is actually served, not merely listed.
    failures = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        for result in pool.map(check_live_page, sorted(expected)):
            if result:
                failures.append(result)
    if failures:
        raise RuntimeError(f"{repo}: published index-page checks failed:\n" + "\n".join(failures[:12]))

    print(f"PASS sitemap: {sitemap_url}")
    print(f"PASS baseurl: {baseurl or '/'}")
    print(f"PASS sitemap URLs: {len(locs)}")
    print(f"PASS landing/category/subcategory indexes: {len(expected)} listed and HTTP 200")


def audit_robots():
    data, status, _ = request(f"{ORIGIN}/robots.txt")
    if status != 200:
        raise RuntimeError(f"robots.txt returned HTTP {status}")
    lines = data.decode("utf-8").splitlines()
    declared = {
        line.split(":", 1)[1].strip()
        for line in lines
        if line.strip().lower().startswith("sitemap:")
    }
    required = {f"{ORIGIN}{baseurl}/sitemap.xml" for baseurl in SITES.values()}
    missing = sorted(required - declared)
    if missing:
        raise RuntimeError("Root robots.txt is missing sitemap declarations:\n" + "\n".join(missing))
    print("\n== Host-level robots.txt ==")
    print(f"PASS {ORIGIN}/robots.txt advertises all {len(required)} publishing sitemaps")


def main():
    global TOKEN
    TOKEN = None
    import os
    TOKEN = os.environ.get("GITHUB_TOKEN")
    failures = []
    for repo, baseurl in SITES.items():
        try:
            audit_site(repo, baseurl)
        except Exception as exc:
            failures.append(f"{repo}: {exc}")
            print(f"FAIL {repo}: {exc}")
    try:
        audit_robots()
    except Exception as exc:
        failures.append(str(exc))
        print(f"FAIL robots.txt: {exc}")
    if failures:
        print(f"\nSITEMAP AUDIT FAILED ({len(failures)} issue(s)).")
        return 1
    print("\nSITEMAP AUDIT PASSED for all five publishing sites.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
