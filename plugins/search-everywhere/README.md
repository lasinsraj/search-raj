# Search Everywhere

A Claude plugin with 30 skills that help a website get found in Google, named by AI assistants, and chosen by customers.

| Area | What it does | Skills |
|---|---|---|
| Start | Plans the work and remembers the site | `seo-start`, `site-profile` |
| SEO | Ranks in search | `seo-audit`, `seo-keywords`, `seo-on-page`, `seo-write`, `seo-refresh`, `seo-schema`, `seo-links`, `seo-local`, `seo-travel`, `seo-shop`, `seo-languages` |
| GEO | Gets named by ChatGPT, Claude, Gemini and Perplexity | `geo-visibility-check`, `geo-citable-content`, `geo-mentions`, `geo-entity` |
| AEO | Becomes the direct answer | `aeo-questions`, `aeo-answers`, `aeo-video` |
| AIO | Lets AI systems read and use the site | `aio-access`, `aio-overviews`, `aio-agent-ready` |
| SXO | Turns searchers into customers | `sxo-clicks`, `sxo-speed`, `sxo-page-experience`, `sxo-convert` |
| Track | Shows what worked | `search-report`, `traffic-drop`, `seo-monthly-plan` |

## Install

- **Claude app:** Customize > Plugins > Add > Upload plugin, then choose the zip.
- **Claude Code:** `/plugin install search-everywhere --marketplace lasinsraj/search-raj`

## Use

Ask in your own words, in English, Sinhala, Tamil or Singlish:

- "Here is my Search Console export. What should I fix first?"
- "Mage site eka check karala SEO plan ekak hadanna: https://example.com"
- "Is my business showing up in ChatGPT?"
- "Me page eke title ekai description ekai hadanna"

## What it needs

The plugin has no paid data. Search volume, rankings, backlinks and traffic come from tools or exports you provide, such as Search Console. The skills say "not measured" instead of guessing. No one can guarantee a ranking or an AI citation.

## Data

Four Python scripts run where Claude runs. They use only Python's standard library. `site_audit.py` requests public pages from the site you name and follows its robots.txt. `compare_audits.py`, `gsc_report.py` and `visibility.py` read files you give them. None of them sends data anywhere else. There are no accounts, keys or tracking.

Search facts were checked on 27 December 2026, with sources in `skills/seo-start/references/search-facts.md`.
