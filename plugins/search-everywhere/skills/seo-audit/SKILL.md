---
name: seo-audit
description: Check a whole website for search problems and return a fix list in order. Use for "SEO audit", "check my site", "site eka check karanna", "why am I not on Google", technical SEO, indexing, crawl errors, broken links, sitemap, canonical, noindex or duplicate titles.
---

# Site audit

Read `house-rules.md` and `search-facts.md` in `${CLAUDE_SKILL_DIR}/../seo-start/references/` first.

## Run the checker

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/site_audit.py https://SITE --max-pages 30 --out seo-audit
```

It follows robots.txt, reads the pages in the sitemap first, fetches at most three at a time, and writes `seo-audit.md` and `seo-audit.json`. Raise `--max-pages` for a bigger site. It needs only Python and network access to the site.

If the network blocks the site, open pages with whatever web tool you have, or ask for saved HTML and run `--html page.html --url ADDRESS`. Without either, check by hand and say which checks you skipped.

## Then use judgement

The checker finds patterns, not causes. Before reporting:

1. **Open the worst pages yourself.** Remove false alarms. A canonical to another URL or a noindex may be deliberate.
2. **Look for one cause behind many lines.** Forty pages with the same title is usually one template.
3. **Check indexing.** Search Console's Pages report is the authority. A `site:` search is only a hint. Pages missing from Google with nothing technically wrong usually have a quality or duplication problem.
4. **Check what the tool can't see:** text that needs JavaScript, content differences on mobile, filter URLs that multiply, several pages aimed at the same search, a firewall blocking bots.
5. **Read pairs marked "same subject".** The checker compares main headings only. Merge pages that answer the same search, and leave pages with different purposes alone.
6. **Compare with the sites that rank** for the main search. What do they offer that this one doesn't? Say which search tool and country the results came from, because they differ, and a web search tool is not the same as Google in the customer's town.
7. **Compare facts by hand** on pages that sell: price, group size, length and age limits in the title, description, text and schema should agree.
8. **Look for sources** in articles that state facts. No link to any outside source is a weakness for readers and for AI citation.

## Before and after

Keep each `seo-audit.json` with its date in the name. On the next check, run the same page limit and compare:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/compare_audits.py audit-2026-11.json audit-2026-12.json
```

It lists what was fixed, what is new, and what is unknown because the page wasn't checked this time. Tell the owner about new high problems first.

## Order of fixes

1. Can't be seen: noindex by mistake, blocked in robots.txt, server errors, broken redirects, empty raw HTML.
2. Seen but confused: duplicates, wrong canonicals, orphan pages, two pages competing.
3. Clear but weak: thin content, poor titles, missing proof.
4. Polish: lengths, share tags, image attributes.

Say plainly when a warning doesn't matter. A slightly long title is not a problem worth a developer's day.

## Report

- **Verdict:** two or three sentences, with the one thing holding the site back most.
- **Fix list:** problem, example URL, why it matters here, exact fix (code or clicks for their platform), effort, how to confirm.
- **What is fine:** so nobody "fixes" it.
- **Not checked.**

This is also the format for a first report on a site with no Search Console data. Once there is data, use search-report.

Give no score out of 100. Tools invent those, and they don't predict ranking. Offer to make the first fix.
