---
name: sxo-clicks
description: Write search titles and descriptions that earn more clicks and match the page. Use for title tags, meta descriptions, low CTR, "impressions but no clicks", "title eka hadanna", share previews or favicon and site name in results.
---

# More clicks from results

Read `${CLAUDE_SKILL_DIR}/../seo-start/references/house-rules.md` first.

1. **Find the pages.** In Search Console, look for queries with many impressions, a position of about 1 to 10, and fewer clicks than your other pages at a similar position. Don't compare with a CTR table from the web, because ads, maps and AI answers change it for each search. No data? Start with the pages that sell.
   With a Search Console export, run `python3 ${CLAUDE_SKILL_DIR}/../search-report/scripts/gsc_report.py export.zip --brand "brand name"` and use the "Seen but not clicked" table.
2. **Look at the live results.** What does everyone promise? What does a searcher fear or need to know?
3. **Write the title:**
   - The subject first, in the searcher's words.
   - Then one true reason to choose this page: price, place, number, speed, proof.
   - Brand last, if there's room. About 50 to 60 characters usually show. Sinhala and Tamil letters are wider, so keep them shorter and check on a phone.
   - Every page has its own.
4. **Write the description:** what they get, one proof, the next step. About 120 to 155 characters. Google often rewrites it, so spend time only on important pages.
5. **Match.** The page's first screen must keep the promise. A title that oversells brings people who leave.
6. **Check the frame:** site name, favicon, breadcrumbs, and `og:title`, `og:description` and `og:image` (1200 x 630) for WhatsApp and Facebook shares.

**Example**

- Before: Home | Sunrise Tours
- After: Private Yala Safari from Tissa, Park Guide Included | Sunrise Tours

Avoid capitals, emoji rows, "best" or "No. 1" without proof, a year that isn't true, and lists of keywords.

## Deliver

| Page | Now | New title (characters) | New description | Reason |
|---|---|---|---|---|

Give two options for the most important page. Change a few pages at a time, note the date, and compare 28 days before and after for the same queries. If position changed as well, the title may not be the cause.
