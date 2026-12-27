<p align="center"><img src="plugins/search-everywhere/.claude-plugin/icon.png" width="96" alt="Search Everywhere icon: a magnifying glass over a rising chart"></p>

<h1 align="center">Search Everywhere</h1>

<p align="center">A Claude plugin that helps a website get found in Google, named by AI assistants, and chosen by customers.</p>

<p align="center">
<a href="https://github.com/lasinsraj/search-raj/actions/workflows/ci.yml"><img src="https://github.com/lasinsraj/search-raj/actions/workflows/ci.yml/badge.svg" alt="CI status"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT license"></a>
</p>

30 skills cover five areas that overlap but ask different questions:

| Area | The question |
|---|---|
| **SEO** Search engine optimization | Can Google find, understand and rank the page? |
| **GEO** Generative engine optimization | Do ChatGPT, Claude, Gemini and Perplexity name the business? |
| **AEO** Answer engine optimization | Is the page the direct answer to a question? |
| **AIO** AI optimization | Can AI systems read and use the site? |
| **SXO** Search experience optimization | Does the visitor click, stay and act? |

## Install

**Claude Code**

```text
/plugin install search-everywhere --marketplace lasinsraj/search-raj
```

On an older version, run these two commands:

```text
/plugin marketplace add lasinsraj/search-raj
/plugin install search-everywhere@lasinsraj-search
```

**Claude app (web, desktop, Cowork)**

Open **Customize > Plugins > Add > Add marketplace** and paste `https://github.com/lasinsraj/search-raj`. You can also download the zip from [Releases](https://github.com/lasinsraj/search-raj/releases) and choose **Upload plugin**.

## Use

Ask in your own words, in English, Sinhala, Tamil or Singlish.

- "Check my site and make an SEO plan: https://example.com"
- "Is my business showing up in ChatGPT?"
- "Lots of impressions but no clicks. Fix my titles."
- "Mage site eka check karala SEO plan ekak hadanna"

Not sure where to begin? Ask for an SEO plan and `seo-start` picks the right skills in the right order.

## Example

The checker run on a small made-up tour site with planted mistakes. [Read the full sample report](examples/sample-audit.md).

![Top of a sample site check, listing problems by severity with the page address for each](examples/sample-audit.png)

The script finds patterns. Claude then opens the pages, removes false alarms and writes the fix list.

## Skills

### Start

| Skill | What it does |
|---|---|
| [`seo-start`](plugins/search-everywhere/skills/seo-start/SKILL.md) | Plan and run everything needed to get a website found, across SEO, GEO, AEO, AIO and SXO, and choose the right skill. |
| [`site-profile`](plugins/search-everywhere/skills/site-profile/SKILL.md) | Save a website's facts once (business, services, places, customers, competitors, languages, goals, access) so every SEO task uses them. |

### SEO

| Skill | What it does |
|---|---|
| [`seo-audit`](plugins/search-everywhere/skills/seo-audit/SKILL.md) | Check a whole website for search problems and return a fix list in order. |
| [`seo-keywords`](plugins/search-everywhere/skills/seo-keywords/SKILL.md) | Find what customers search for and map each search to one page. |
| [`seo-on-page`](plugins/search-everywhere/skills/seo-on-page/SKILL.md) | Improve one existing page so it ranks and reads better, covering title, headings, content gaps, images, internal links and URL. |
| [`seo-write`](plugins/search-everywhere/skills/seo-write/SKILL.md) | Write a new web page or article that deserves to rank and be quoted, from brief to finished copy. |
| [`seo-refresh`](plugins/search-everywhere/skills/seo-refresh/SKILL.md) | Update, merge or remove old pages so the site gets stronger without new content. |
| [`seo-schema`](plugins/search-everywhere/skills/seo-schema/SKILL.md) | Write or fix structured data (schema, JSON-LD) that Google supports for a page. |
| [`seo-links`](plugins/search-everywhere/skills/seo-links/SKILL.md) | Earn links from other sites and strengthen links inside the site. |
| [`seo-local`](plugins/search-everywhere/skills/seo-local/SKILL.md) | Get a local business into Google Maps and nearby searches. |
| [`seo-travel`](plugins/search-everywhere/skills/seo-travel/SKILL.md) | Get tours, safaris, activities, hotels and homestays found by travellers in Google, AI assistants and booking sites. |
| [`seo-shop`](plugins/search-everywhere/skills/seo-shop/SKILL.md) | Improve an online shop in search and AI shopping, covering product pages, category pages, filters, Merchant Center feeds and stock. |
| [`seo-languages`](plugins/search-everywhere/skills/seo-languages/SKILL.md) | Set up a site for several languages or countries, covering hreflang, URL structure, translation and local keywords. |

### GEO

| Skill | What it does |
|---|---|
| [`geo-visibility-check`](plugins/search-everywhere/skills/geo-visibility-check/SKILL.md) | Measure whether ChatGPT, Claude, Gemini, Perplexity and Google's AI name or cite a business, and who they name instead. |
| [`geo-citable-content`](plugins/search-everywhere/skills/geo-citable-content/SKILL.md) | Rewrite or create pages that AI assistants choose to cite, with specific facts, prices, evidence and fair comparisons. |
| [`geo-mentions`](plugins/search-everywhere/skills/geo-mentions/SKILL.md) | Earn honest mentions on the third-party pages that AI assistants already cite, such as lists, review sites, news, forums and YouTube. |
| [`geo-entity`](plugins/search-everywhere/skills/geo-entity/SKILL.md) | Make search engines and AI understand exactly who a business or person is and fix wrong facts about them. |

### AEO

| Skill | What it does |
|---|---|
| [`aeo-questions`](plugins/search-everywhere/skills/aeo-questions/SKILL.md) | Find the real questions customers ask before buying and plan where to answer each. |
| [`aeo-answers`](plugins/search-everywhere/skills/aeo-answers/SKILL.md) | Write clear direct answers that can win featured snippets, voice answers and AI quotes. |
| [`aeo-video`](plugins/search-everywhere/skills/aeo-video/SKILL.md) | Make YouTube and short videos answer searches and get found in Google, YouTube and AI answers. |

### AIO

| Skill | What it does |
|---|---|
| [`aio-access`](plugins/search-everywhere/skills/aio-access/SKILL.md) | Check and set which AI and search crawlers can read a site through robots.txt, snippets, firewall and JavaScript. |
| [`aio-overviews`](plugins/search-everywhere/skills/aio-overviews/SKILL.md) | Improve a page's chance of appearing in Google AI Overviews and AI Mode and handle lost clicks. |
| [`aio-agent-ready`](plugins/search-everywhere/skills/aio-agent-ready/SKILL.md) | Make a website usable by AI agents that browse, fill forms and book for people, which also improves accessibility. |

### SXO

| Skill | What it does |
|---|---|
| [`sxo-clicks`](plugins/search-everywhere/skills/sxo-clicks/SKILL.md) | Write search titles and descriptions that earn more clicks and match the page. |
| [`sxo-speed`](plugins/search-everywhere/skills/sxo-speed/SKILL.md) | Make a website load and respond faster and pass Core Web Vitals. |
| [`sxo-page-experience`](plugins/search-everywhere/skills/sxo-page-experience/SKILL.md) | Review a page as a visitor from search and fix what makes people leave, on mobile first. |
| [`sxo-convert`](plugins/search-everywhere/skills/sxo-convert/SKILL.md) | Turn search visitors into calls, WhatsApp messages, bookings or sales. |

### Track

| Skill | What it does |
|---|---|
| [`search-report`](plugins/search-everywhere/skills/search-report/SKILL.md) | Write a clear search performance report from Search Console, Analytics, Business Profile, Bing or AI visibility data. |
| [`traffic-drop`](plugins/search-everywhere/skills/traffic-drop/SKILL.md) | Find out why Google traffic or rankings fell and plan recovery. |
| [`seo-monthly-plan`](plugins/search-everywhere/skills/seo-monthly-plan/SKILL.md) | Build a realistic monthly SEO and AI search routine or content calendar and keep it going. |

## Principles

- **No invented numbers.** Search volume, rankings, backlinks and traffic need a source you provide, such as Search Console. Otherwise the skills say "not measured".
- **No invented proof.** Missing facts are marked `[NEEDS: ...]`.
- **Dated facts with sources.** [search-facts.md](plugins/search-everywhere/skills/seo-start/references/search-facts.md) separates official statements from studies and opinion. Last checked 27 December 2026.
- **No spam.** The skills refuse bought links, fake reviews and mass-produced pages.
- **No guarantees.** Nobody can promise a ranking or an AI citation.

## The scripts

All four need only Python 3.10 or later, with nothing to install.

```bash
cd plugins/search-everywhere/skills
python3 seo-audit/scripts/site_audit.py https://example.com --max-pages 30
python3 seo-audit/scripts/compare_audits.py november.json december.json
python3 search-report/scripts/gsc_report.py this-month.zip --previous last-month.zip --brand "Your Brand"
python3 geo-visibility-check/scripts/visibility.py log.csv --brand "Your Brand"
```

`site_audit.py` requests public pages from the site you name, follows its robots.txt and waits between requests. The other three read files on your computer. None of them sends data anywhere else.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE)
