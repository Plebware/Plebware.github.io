---
layout: default
title: "Space Science — Exploring the Universe."
description: "Explore astronomy, the Solar System, stars, galaxies, space exploration and the science that helps us understand our universe."
permalink: /study/space-science/
date: 2026-12-11
category: "study"
tags: [astronomy, space-science, universe, planets, stars, galaxies, space-exploration]
mode: "study"
author: "Otto Brinkmeier"
---

<link rel="stylesheet" href="{{ '/assets/css/editorial-preview.css' | relative_url }}">

<script>document.body.classList.add('page-mode', 'page-study');</script>

<div class="pw-home pw-mode-home">

<section class="pw-hero" aria-labelledby="space-science-title">
  <div class="pw-hero-copy">
    <p class="pw-eyebrow">PlebWare · Study · Space Science.</p>
    <h1 id="space-science-title">Explore the universe. Understand our place in it.</h1>
    <p class="pw-hero-lead">From our own Solar System to distant stars and galaxies, discover the science, discoveries and extraordinary questions that make space such a fascinating subject.</p>
    <div class="pw-actions">
      <a class="pw-button" href="#space-science-library">Explore Space Science ↓</a>
      <a class="pw-button pw-button-secondary" href="/study/">Return to Study.</a>
    </div>
  </div>
  <div class="pw-hero-media">
    <img src="{{ '/assets/images/03-study.webp' | relative_url }}" alt="PlebWare Study — learning about astronomy, space exploration and the universe." fetchpriority="high">
  </div>
</section>

<!-- PLEBVOX:START -->

<section class="pw-section" aria-labelledby="space-science-welcome">
  <div class="pw-section-head">
    <div>
      <p class="pw-eyebrow">Curiosity has no limits.</p>
      <h2 id="space-science-welcome">A universe of questions waiting to be explored.</h2>
    </div>
  </div>
  <p class="pw-section-intro">Space is vast, beautiful and sometimes difficult to comprehend. This learning shelf makes astronomy and space science approachable through clear explanations, fascinating facts, scientific discoveries and practical examples. You do not need to be an astronomer to begin. Bring your curiosity and explore one question at a time.</p>
</section>

<!-- PLEBVOX:END -->

<section class="pw-section" aria-labelledby="space-science-topics">
  <div class="pw-section-head">
    <div>
      <p class="pw-eyebrow">A universe of subjects.</p>
      <h2 id="space-science-topics">What can you explore?</h2>
    </div>
  </div>
  <p class="pw-section-intro">The Space Science collection will grow across subjects such as these:</p>
  <div class="pw-feature-grid">
    <article class="pw-feature"><div class="pw-feature-copy"><p class="pw-eyebrow">☀️ Our neighbourhood.</p><h3>The Solar System.</h3><p>Explore the Sun, planets, moons, asteroids, comets and the remarkable worlds close to home.</p></div></article>
    <article class="pw-feature"><div class="pw-feature-copy"><p class="pw-eyebrow">⭐ Stellar wonders.</p><h3>Stars and Exoplanets.</h3><p>Discover how stars are born, how they evolve, and what we are learning about planets orbiting other suns.</p></div></article>
    <article class="pw-feature"><div class="pw-feature-copy"><p class="pw-eyebrow">🌌 Beyond our galaxy.</p><h3>Galaxies and the Universe.</h3><p>Look beyond the Milky Way to distant galaxies, cosmic structures, black holes and the scale of the observable universe.</p></div></article>
    <article class="pw-feature"><div class="pw-feature-copy"><p class="pw-eyebrow">🚀 Human exploration.</p><h3>Space Exploration.</h3><p>Follow spacecraft, space telescopes, robotic explorers and humanity's continuing effort to understand space.</p></div></article>
    <article class="pw-feature"><div class="pw-feature-copy"><p class="pw-eyebrow">💡 The science of space.</p><h3>Physics and Astronomy.</h3><p>Understand light, gravity, orbits, distance, time and the scientific principles behind astronomical discoveries.</p></div></article>
    <article class="pw-feature"><div class="pw-feature-copy"><p class="pw-eyebrow">🧭 Looking up.</p><h3>Observing the Night Sky.</h3><p>Learn about constellations, sky maps, planetarium software and ways to explore the night sky from Earth.</p></div></article>
  </div>
</section>

<section class="pw-section" id="space-science-library" aria-labelledby="space-science-library-heading">
  <div class="pw-section-head">
    <div>
      <p class="pw-eyebrow">Learn something extraordinary.</p>
      <h2 id="space-science-library-heading">Space Science articles.</h2>
    </div>
  </div>
  <p class="pw-section-intro">Browse the latest explanations, discoveries and learning resources in this collection.</p>

  {% assign posts = site.posts | where_exp: "post", "post.path contains 'study/space-science/_posts/'" | sort: 'date' | reverse %}
  {% if posts.size > 0 %}
    <div class="pw-article-grid">
      {% for post in posts %}
        <article class="pw-article-card">
          <span class="pw-article-mode">Space Science</span>
          <h3><a href="{{ post.url | relative_url }}">{{ post.title | escape }}</a></h3>
          <time datetime="{{ post.date | date: '%Y-%m-%d' }}">{{ post.date | date: "%d %B %Y" }}</time>
          {% if post.description %}
            <p>{{ post.description | escape }}</p>
          {% elsif post.excerpt %}
            <p>{{ post.excerpt | strip_html | normalize_whitespace | truncate: 150 }}</p>
          {% else %}
            <p>Explore this article in the PlebWare Space Science collection.</p>
          {% endif %}
          <a class="pw-read-link" href="{{ post.url | relative_url }}">Read article →</a>
        </article>
      {% endfor %}
    </div>
  {% else %}
    <p class="pw-note">The Space Science library is just getting started. New articles will appear here as they are published.</p>
  {% endif %}
</section>

<section class="pw-section pw-bottom-cta" aria-labelledby="space-science-cta">
  <div>
    <p class="pw-eyebrow">One question can open a universe.</p>
    <h2 id="space-science-cta">Keep looking up. Keep learning.</h2>
    <p>Continue exploring the wider Study library, where curiosity becomes understanding and knowledge grows one step at a time.</p>
  </div>
  <a class="pw-button" href="/study/">Explore all Study topics →</a>
</section>

</div>
