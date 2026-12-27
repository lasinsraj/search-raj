---
name: geo-visibility-check
description: Measure whether ChatGPT, Claude, Gemini, Perplexity and Google's AI name or cite a business, and who they name instead. Use for "am I on ChatGPT", AI visibility, share of voice, brand mentions in AI, "ChatGPT eke mage business eka enawada".
---

# AI visibility check

Read `house-rules.md` and `search-facts.md` in `${CLAUDE_SKILL_DIR}/../seo-start/references/` first.

AI answers change between runs, accounts and countries. One screenshot proves nothing, so measure rates.

1. **Write 10 to 20 prompts** a real customer would type. Leave the brand name out of most of them.
   - Choosing: "best family safari company in Yala"
   - Problem: "how do I see leopards without a crowded jeep"
   - Comparing: "X or Y for a 3 day trip"
   - Price: "how much does a private Yala safari cost"
   - Brand, two at most: "is [brand] reliable". Keep these in a separate log, since they inflate the result.
2. **Run them.** Each prompt at least three times per engine, in a new chat, with memory off and search on. Use only engines you can really open. If you can't open them, give the person the prompts and the log to fill in. Never write down what an engine "would probably say". Asking yourself is not a test of the public Claude app.
3. **Log every answer** in a CSV:

```csv
date,engine,prompt,run,brand_mentioned,site_cited,position,brands_named,sources,sentiment
2026-12-27,ChatGPT,best family safari company in Yala,1,no,no,,Brand A;Brand B,tripadvisor.com;example.com,
```

4. **Summarise:**

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/visibility.py log.csv --brand "Brand" --previous last-month.csv
```

   It gives rates with a likely range, competitors, sources, and prompts where the brand is missing.
5. **Read the sources.** The pages that engines cite again and again are the work list. Sort them: own site, competitor, review site, forum, news, "best of" list, video.
6. **Check facts.** Note every wrong statement about the business and where it probably came from.

## Deliver

Rates by engine with number of runs, the brands named most, the ten sources that matter most, wrong facts, and the next step for each gap:

| Gap | Skill |
|---|---|
| Site can't be read | aio-access |
| Cited pages are about something you haven't covered | geo-citable-content |
| Cited pages are on other sites | geo-mentions |
| Facts are wrong or mixed up | geo-entity |

Set expectations. In one large study small brands appeared in about 11% of relevant answers. Repeat monthly with the same prompts. Also use Search Console's generative AI report and Bing's AI Performance report, which are first-hand data.
