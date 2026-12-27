# Site check: https://blue-harbour.example

> Sample output of `site_audit.py`. Blue Harbour is a made-up business on a test site with planted mistakes. The test ran on a local address, so the address was replaced and the https warning removed.

2026-12-27. 6 pages checked. 0 addresses in the sitemap.

Problems found: 3 high, 8 medium, 1 low.

## [high] GEO: OAI-SearchBot is blocked, so ChatGPT search can't use the home page.
- https://blue-harbour.example

## [high] SEO: Page could not be opened.
- https://blue-harbour.example/old-offer/ (404; linked from https://blue-harbour.example/, https://blue-harbour.example/best-time/, https://blue-harbour.example/boat-tour/)

## [high] SEO: Structured data is not valid JSON, so it is ignored.
- https://blue-harbour.example/snorkelling/ (Illegal trailing comma before end of object: line 1 column 19 (char 18))

## [medium] SEO: Same title as other pages.
- https://blue-harbour.example/boat-tour/ (2 pages share it)
- https://blue-harbour.example/snorkelling/ (2 pages share it)

## [medium] AIO: Clickable div or span elements with no role. Use button or a.
- https://blue-harbour.example/contact/ (1)

## [medium] AIO: Form fields have no label, so people using screen readers and AI agents can't tell what they are.
- https://blue-harbour.example/contact/ (2)

## [medium] SEO: Images have no alt attribute.
- https://blue-harbour.example/boat-tour/ (2 of 2)

## [medium] SEO: Two pages seem to cover the same subject and may compete. Read both, then merge or separate them.
- https://blue-harbour.example/best-time/ (and https://blue-harbour.example/guide/best-time-dolphins/)

## [medium] SEO: Product structured data is missing fields Google needs.
- https://blue-harbour.example/boat-tour/ (offers, review or aggregateRating)

## [medium] SEO: No working XML sitemap found.
- https://blue-harbour.example (https://blue-harbour.example/sitemap.xml: status 404)

## [medium] SXO: No meta description, so Google picks its own text.
- https://blue-harbour.example/boat-tour/

## [low] SXO: Images have no width and height in the HTML. Unless CSS reserves the space, the page can jump.
- https://blue-harbour.example/boat-tour/ (2 of 2)

## Crawlers on the home page (from robots.txt only)

| Bot | Used for | Group | Allowed |
|---|---|---|---|
| Googlebot | Google Search, AI Overviews, AI Mode | search | yes |
| Bingbot | Bing and Copilot | search | yes |
| OAI-SearchBot | ChatGPT search | search | no |
| Claude-SearchBot | Claude search | search | yes |
| PerplexityBot | Perplexity | search | yes |
| Applebot | Apple search | search | yes |
| Amzn-SearchBot | Amazon search | search | yes |
| Meta-WebIndexer | Meta AI search | search | yes |
| MistralAI-Index | Mistral search | search | yes |
| DuckAssistBot | DuckDuckGo answers | search | yes |
| ChatGPT-User | ChatGPT, a user asked | user | yes |
| Claude-User | Claude, a user asked | user | yes |
| Perplexity-User | Perplexity, a user asked | user | yes |
| GPTBot | OpenAI training | training | yes |
| ClaudeBot | Anthropic training | training | yes |
| Google-Extended | Gemini training and grounding | training | yes |
| Applebot-Extended | Apple training | training | yes |
| Meta-ExternalAgent | Meta training | training | yes |
| CCBot | Common Crawl | training | yes |

## Not checked

Rankings, backlinks, Search Console data, Core Web Vitals, JavaScript-rendered content, and whether a firewall or CDN blocks bots that robots.txt allows.
