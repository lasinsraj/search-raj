---
name: sxo-speed
description: Make a website load and respond faster and pass Core Web Vitals. Use for page speed, slow site, LCP, INP, CLS, PageSpeed Insights, Lighthouse, WordPress speed, heavy images or "site eka slow".
---

# Speed

Read `house-rules.md` and `search-facts.md` in `${CLAUDE_SKILL_DIR}/../seo-start/references/` first.

1. **Get real numbers.** PageSpeed Insights (pagespeed.web.dev) shows field data from real visitors at the top and a lab test below. Field data is what counts for Core Web Vitals. A small site may have none, and then the lab test on mobile is the best guide. To open it with a browser or scraping tool, load `https://pagespeed.web.dev/analysis?url=PAGE` and wait about 50 seconds for the result. The PageSpeed API often refuses requests without a key (error 429). If neither works, ask for the link or a screenshot. Never estimate a score from the HTML.
2. **Test the page types that matter:** home, main service or product, article. One template fix repairs many pages.
3. **Work on the failing metric:**

| Metric | Good | Usual causes | First fixes |
|---|---|---|---|
| LCP, main content appears | 2.5 s or less | Big hero image, slow server, late fonts or scripts | Resize and compress to WebP or AVIF, `fetchpriority="high"` on the hero and no lazy loading there, page cache, CDN |
| INP, reaction to a tap | 200 ms or less | Heavy scripts, chat, trackers, sliders | Remove unused scripts, delay chat until needed, split long tasks |
| CLS, things jumping | 0.1 or less | Images with no size, late banners, font swap | Width and height, reserved space, matching fallback font |

4. **Fix in this order:** remove what isn't needed, shrink what stays, load the rest later, then cache.

**WordPress:** use one cache plugin, not three. Check the theme or page builder, unused plugins, and image sizes. Update PHP on a staging copy first.
**Builders such as Wix, Shopify or Lovable:** you can't change the server, so focus on images, apps, fonts and scripts.

**Don't fix what isn't broken.** If CLS is already good, missing image sizes are not worth the work.

**Mobile data matters.** Many customers use mid-range phones on 4G. Look at total page weight, not only the score.

## Safety

Take a backup, change one thing at a time, and test forms, checkout and menus after each. Speed plugins that delay scripts often break these.

Deliver the measured numbers with date and source, the three fixes with the most effect, exact code or settings, and what to re-test. Lab results change at once. Field data covers 28 days, so wait that long. Speed rarely lifts a weak page above a useful one, so say so when content is the real problem.
