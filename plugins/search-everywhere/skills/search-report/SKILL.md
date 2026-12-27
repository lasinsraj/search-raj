---
name: search-report
description: Write a clear search performance report from Search Console, Analytics, Business Profile, Bing or AI visibility data. Use for monthly SEO reports, client reports, "report ekak hadanna", KPI tracking or explaining whether SEO is working.
---

# Search report

Read `house-rules.md` and `search-facts.md` in `${CLAUDE_SKILL_DIR}/../seo-start/references/` first.

No data yet, or the first look at a site? Use the seo-audit report format instead, and list the access needed for next time.

1. **Get the data:** exports, a connected tool or screenshots. Useful files: Search Console performance (queries, pages, countries, devices, dates) and generative AI report, Bing AI Performance, Analytics key events, Business Profile actions, the AI visibility log.
2. **Check it.** Same date ranges and lengths, whole weeks, correct property. The last two or three days in Search Console may be incomplete. Query exports leave out rare queries, so their total is lower than the page total. Calculate with a script, not in your head:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/gsc_report.py this-period.zip --previous last-period.zip --brand "brand name"
```

   The export comes from Search Console: Performance > Export > Download CSV. The script shows totals, brand share, searches seen but not clicked, searches close to page one, and pages that gained or lost.
3. **Compare** with the previous period and the same period last year if seasonal, which tourism and retail always are.
4. **Split brand and non-brand** searches. Growth in people searching the name is good, but it isn't SEO growth.
5. **Explain changes** with evidence: which pages, queries, countries or devices moved. Then list work done, Google updates and season. Write "happened after", not "because of", unless you can show it.

## Format

1. **In one paragraph:** better or worse, by how much, what it meant for leads or sales.
2. **Numbers:** a small table with this period, last period, last year and change. Leads first, then clicks, impressions, AI visibility. Average position goes last, because it moves when new queries appear.
3. **What moved:** three to five points, each with a page or query.
4. **What we did,** and what can be said about the effect so far.
5. **Problems and risks.**
6. **Next month:** three jobs, with who does them.
7. **Data notes:** sources, dates, gaps.

Write for an owner with two minutes. Report bad months plainly. Never hide a fall behind impressions. Show rates with counts: "3 leads to 6" says more than "+100%".

Write it as a document, or in the format they ask for. Use charts only where a trend matters. If traffic fell sharply, use traffic-drop.
