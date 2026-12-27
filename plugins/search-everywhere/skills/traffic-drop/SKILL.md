---
name: traffic-drop
description: Find out why Google traffic or rankings fell and plan recovery. Use for sudden traffic loss, core update or spam update impact, manual action, deindexed pages, a drop after a redesign or migration, "traffic baswela", "rank eka giya".
---

# Traffic drop

Read `house-rules.md` and `search-facts.md` in `${CLAUDE_SKILL_DIR}/../seo-start/references/` first.

Find the cause before changing anything. Panic edits make it worse and hide the evidence.

1. **Is it real?** Check that Analytics still works (tag removed, consent change). If Search Console clicks are steady, the tracking is at fault.
2. **When and what?** Note the exact start day, sudden or gradual. Compare equal periods. Split by page, query, country, device, search type, brand and non-brand.
   With two Search Console exports, run `python3 ${CLAUDE_SKILL_DIR}/../search-report/scripts/gsc_report.py after.zip --previous before.zip --brand "brand name"`.
3. **Read the pattern:**

| Pattern | Likely cause | Check |
|---|---|---|
| Whole site, overnight | Noindex, robots.txt, server, hack, removal, manual action | Search Console: Manual actions, Security, Pages, Crawl stats |
| Began on a release or redesign | Changed URLs, lost redirects, missing text | Compare with the Wayback Machine and old sitemap |
| Began with a Google update | Quality or relevance judged again | Google's Search Status dashboard for exact dates |
| Impressions steady, clicks down | AI answer, ads or a new layout | Live results for the top queries |
| Impressions down, position steady | Less demand or season | Last year, Google Trends |
| One group of pages | Template, topic or a stronger competitor | Compare with the pages that rank now |
| One query | Two own pages competing, or a competitor | Which page ranked before and now |

4. **Run seo-audit** to rule out technical causes.
5. **State the cause with confidence:** high, medium or low, the evidence, and what would prove it wrong. There may be two causes.

## Recovery

- **Technical:** fix now, then ask Google to re-inspect key pages.
- **Move or redesign:** redirect every old URL to its closest new page, not all to the home page. Bring back lost content.
- **Core update:** wait at least a week after it ends before judging. Then compare honestly with what now ranks, and improve or merge weak pages across the site. There is no quick fix, and recovery may take months or a later update.
- **Spam update or manual action:** stop the practice, remove it fully, record what was done. For a manual action, send a reconsideration request that admits the facts. The owner approves it.
- **Hacked:** restore a clean backup, change passwords, update, then request a review.

Don't delete many pages, disavow links or change domain on a guess.

Deliver the timeline, cause with confidence, clicks lost by group, actions in order, and dates to check.
