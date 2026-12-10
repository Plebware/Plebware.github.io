---
layout: post
title: "Why Is Our Budget Broken?"
date: 2026-06-23
---

<!-- PLEBVOX:START -->

# 💸 Why Is Our Budget Broken?

📍 **Written from a misty morning at City Deep Fresh Produce Market, Johannesburg**

This morning I found myself standing at City Deep Fresh Produce Market, surrounded by fresh produce, trucks, traders, and the usual bustle of commerce.

At the same time, I was reading 📗 *Howard's End* by E.M. Forster.

Books can be a welcome distraction. They can transport us into another world for a while. Sadly, however much I throw myself into reading, writing, Linux projects, or creative pursuits, none of it changes the reality of being short of cash.

The bills remain.

The prices continue to rise.

And the budget continues to struggle.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🤔 The Coffee Incident!

Just yesterday I made a trip to the local shop to buy a tin of coffee.

What I discovered was another price increase.

A 750-gram tin of Nescafé Ricoffy had increased from **R175** to **R185**.

That is a **R10 increase in a single week**.

Many people will immediately say:

> "Coffee is a luxury. Switch to tea."

Perhaps they are right.

The problem is that I am not particularly fond of tea.

If I had to choose, I would rather drink plain water than force myself to drink something I do not enjoy.

But the coffee itself is not really the issue.

The issue is what the increase represents.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## ❓ The Questions I Keep Asking!

Why is our budget broken?

Why is the approximately **R750 per week** I earn from moonlighting no longer enough?

Why do ordinary household items seem to rise in price faster than income?

Why does every trip to the shop seem to cost more than the previous one?

These are not merely complaints.

They are questions that deserve answers.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## ☕ Doing the Maths!

According to supplier pricing, the coffee costs approximately **R150** from Yarona.

The current shelf price is **R185**.

### Complete Markup!

* Supplier Cost: **R150**
* Selling Price: **R185**
* Difference: **R35**

Calculation:

```text
R35 ÷ R150 × 100 = 23.33%
```

The total markup from supplier cost to shelf price is therefore:

**23.33%**

### Step-by-Step Breakdown!

The increase happened in two stages.

#### Stage 1!

```text
R150 → R175
```

Increase:

```text
R25 ÷ R150 × 100 = 16.67%
```

#### Stage 2!

```text
R175 → R185
```

Increase:

```text
R10 ÷ R175 × 100 = 5.71%
```

When combined, the total increase from supplier cost to current shelf price is approximately:

**23.33%**

The latest R10 increase may not look significant on its own.

However, when viewed alongside the previous increase, the coffee now costs almost a quarter more than its original supplier price.

For pensioners and low-income earners, these small increases add up very quickly.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## ⚡ The Electricity Quandary!

Coffee is only one part of the problem.

Electricity has become another major expense.

Prior to **24 October 2025**, electricity was included in our rent.

At that time, our monthly rent was:

```text
R1800
```

Then prepaid electricity meters were installed.

From my perspective, this was done without prior written notice.

The rent remained at **R1800**, but electricity was no longer effectively included.

Since then we have been spending approximately:

```text
R200 per week
```

on prepaid electricity.

That amounts to approximately:

```text
R800 per month
```

additional expenditure.

As a result, our effective housing cost has risen to around:

```text
R2800 per month
```

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## ⚖️ Why It Feels Unfair!

The financial burden is difficult enough.

What makes it feel particularly unfair is the apparent inconsistency in how electricity costs are being handled among tenants.

For example:

* Jullian's mother reportedly received a **R300 rebate** relating to electricity.
* Sharon, who occupies Room Two, pays **R1500 rent plus prepaid electricity**.
* Jullian and I pay **R1800 rent**, and because there are two of us sharing, we effectively pay additional electricity costs on top of that.

The result is that different tenants appear to be carrying different financial burdens despite living under the same property arrangements.

Whether this is justified or not is a separate discussion.

What matters is that the lack of consistency creates understandable questions about fairness.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 📈 The Bigger Picture!

Coffee prices.

Electricity costs.

Rent.

Food.

Transport.

These are not isolated expenses.

Together they form a pattern.

A budget rarely breaks because of a single catastrophic event.

More often it breaks because dozens of small increases occur over time.

Each increase appears manageable on its own.

Yet together they quietly consume what little financial breathing room remains.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 📝 Conclusion!

When people ask why the budget is broken, the answer is not a mystery.

The evidence is visible in everyday life.

A tin of coffee that costs more each week.

Electricity that was once included but now comes with an additional charge.

Income that remains relatively static while expenses continue to climb.

None of these factors alone tell the whole story.

Together, however, they paint a clear picture.

And that tin of coffee?

☕

**_It's getting expensive very fast._**

----

<!-- Comments Section -->
<div id="comments-section">
    <h3>💬 Comments</h3>
    <div id="utterances-container"></div>
</div>

<script>
    // === UTTERANCES WITH DYNAMIC THEME ===
    (function() {
        'use strict';
        
        let currentTheme = null;
        
        function loadUtterances(theme) {
            const container = document.getElementById('utterances-container');
            if (!container) return;
            
            // Clear container
            container.innerHTML = '';
            
            // Create new script
            const script = document.createElement('script');
            script.src = 'https://utteranc.es/client.js';
            script.setAttribute('repo', 'plebware/plebware.github.io');
            script.setAttribute('issue-term', 'pathname');
            script.setAttribute('theme', theme);
            script.setAttribute('crossorigin', 'anonymous');
            script.async = true;
            
            // Add to container
            container.appendChild(script);
            currentTheme = theme;
        }
        
        function getTheme() {
            const isDark = document.body.classList.contains('dark-theme');
            return isDark ? 'github-dark' : 'github-light';
        }
        
        // Initialize on page load
        function init() {
            const theme = getTheme();
            loadUtterances(theme);
        }
        
        // Handle theme changes
        function onThemeChange() {
            const newTheme = getTheme();
            if (newTheme !== currentTheme) {
                loadUtterances(newTheme);
            }
        }
        
        // Listen for theme changes via custom event
        document.addEventListener('themeChanged', onThemeChange);
        
        // Also listen for class changes as backup
        const observer = new MutationObserver(function(mutations) {
            mutations.forEach(function(mutation) {
                if (mutation.attributeName === 'class') {
                    onThemeChange();
                }
            });
        });
        
        // Start everything when DOM is ready
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', function() {
                init();
                observer.observe(document.body, { 
                    attributes: true, 
                    attributeFilter: ['class'] 
                });
            });
        } else {
            init();
            observer.observe(document.body, { 
                attributes: true, 
                attributeFilter: ['class'] 
            });
        }
        
    })();
</script>


-----

<!-- PLEBVOX:END -->
