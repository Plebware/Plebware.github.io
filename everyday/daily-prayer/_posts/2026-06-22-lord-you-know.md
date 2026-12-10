---
layout: post
title: "God Help Us!"
date: 2026-06-22
---

<!-- PLEBVOX:START -->

# Father God, I Need Intervention!

<img src="assets/images/lord-i-need-you.png"
     alt="Lord I Need You"
     height="200">
     

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## You Know, Lord... You Know!

It is with reluctance and a sense of dread that I have opened my word processor to tell it as it is.

People often say that the truth will set you free, but being truthful is not always comfortable. Then again, I can confidently say that the Truth is Jesus Christ—our Lord and our Saviour.
One thing I know from practical experience is that Jullian and I are genuinely struggling to make ends meet. The realisation that missing even a single day's income can have severe repercussions is sobering enough. Losing multiple days of income is catastrophic.

At the moment, there is enough food for only a few more days. Everything is running out. Our gas supply is almost exhausted, and the electricity seems to disappear as quickly as we can afford to purchase it. Constantly juggling priorities and trying to decide which bills must be paid first is enough to drive a man balmy.

Even memories have become painful. Thinking back on the sights and sounds of the neighbourhood in which we live is increasingly difficult. In just the past few weeks, I have personally witnessed white South Africans rummaging through refuse bags in search of food. Recalling conversations with people I meet in the shops or pass on the streets is no more encouraging.

I remember speaking with a coloured gentleman who lives in a block of flats not far from our property. He reminisced about how excited he and his wife had been when they first moved there several years ago. He spoke fondly of how clean and pristine the suburb of Forest Hill had been less than a decade ago.

Then he pointed toward a pile of refuse bags that had been torn apart and strewn across the sidewalk.

"Look what it has turned into now," he said, the pain and regret evident in his voice.

He then added, "We're even considering moving to a place like Klerksdorp."

Indeed, it is difficult to comprehend the level of degradation that has befallen the residents of Forest Hill. Yet, from what I have observed while driving throughout Johannesburg, this decline extends far beyond a single suburb. It appears to affect much of the greater Johannesburg area.

There can be little doubt that those entrusted with governing Johannesburg have failed in their responsibility to provide essential services. The consequences of that failure are visible in the deteriorating infrastructure, the mounting refuse, and, most tragically, in the growing hardship faced by ordinary people simply trying to survive.

Father, You know our situation better than we do. You see every struggle, every unpaid bill, every concern, every empty cupboard, and every anxious thought. You know the burdens that Jullian and I carry, and You know how desperately we need Your intervention.

Lord, I ask not only for provision, but for mercy. Open doors that no man can shut. Make a way where there seems to be no way. Grant us wisdom to navigate these difficult days, strength to endure them, and faith to trust You even when circumstances appear overwhelming.

You know, Lord. You know.

Amen.

-----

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
