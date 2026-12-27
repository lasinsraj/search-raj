---
name: seo-keywords
description: Find what customers search for and map each search to one page. Use for keyword research, topic ideas, search intent, content clusters, "what should I rank for", "keywords hoyanna", competitor keyword gaps, or Sinhala, Tamil and Singlish keywords.
---

# Keywords and topics

Read `${CLAUDE_SKILL_DIR}/../seo-start/references/house-rules.md` first.

## Collect

1. **Start from the sale.** List services, problems solved, places, customer types and price questions from the site profile.
2. **Use real data where it exists:** Search Console queries, Google Ads Keyword Planner, a connected SEO tool, on-site search, WhatsApp and email questions. Customer messages are often better than any tool.
   With a Search Console export, run `python3 ${CLAUDE_SKILL_DIR}/../search-report/scripts/gsc_report.py export.zip --brand "brand name"`. The "Close to page one" table is the quickest win.
3. **Look at live results** for the main terms: suggested searches, related questions, the kind of page that ranks.
4. **Check competitors:** which pages do they have that this site lacks?
5. **Cover how people really type.** Local buyers may use English, native script and romanised spelling for the same thing. Tourists use different words from locals. Long, chatty searches are growing, so include full questions.

Volume and difficulty need a source. Without one, leave the column as "not measured".

## Decide intent from the results page

Search the term and see what ranks. If Google shows lists, a single service page will struggle. If it shows a map, the job is seo-local. If it shows tools or videos, make that. If big marketplaces fill the page (Expedia, Amazon, Booking), aim for a narrower search they answer badly, and consider being listed on them too. If an AI answer covers it completely, expect fewer clicks and favour searches where the person still needs to act.

## Group and map

Put terms together when the same pages rank for them. One group gets one page. Never make separate pages for "cheap X", "best X" and "X price" when one page answers all three, because Google treats near-copies made for variations as spam.

| Group | Main term | Other wordings | Intent | Value to the business (1-3) | Chance to win (1-3) | Page (existing or new) | Data source |
|---|---|---|---|---|---|---|---|

- **Value 3:** the searcher is ready to buy what earns the most.
- **Chance 3:** weak, old or off-topic pages rank now. **Chance 1:** only big brands and official sites.

Sort by value times chance. Improve an existing page before planning a new one.

## Deliver

The table, the first five pages to work on with reasons, terms to ignore with reasons, and any two pages of theirs that compete for one term. Offer a spreadsheet. Next step: seo-on-page for existing pages, seo-write for new ones.
