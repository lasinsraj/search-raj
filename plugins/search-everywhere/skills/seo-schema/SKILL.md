---
name: seo-schema
description: Write or fix structured data (schema, JSON-LD) that Google supports for a page. Use for schema markup, rich results, star ratings, product, local business, hotel, tour, event, recipe, video, breadcrumb or article markup, and Search Console structured data errors.
---

# Structured data

Read `house-rules.md` and `search-facts.md` in `${CLAUDE_SKILL_DIR}/../seo-start/references/` first.

Schema helps search engines understand a page and can earn a richer listing. Google says it isn't needed for AI answers. Don't sell it as a ranking trick.

1. **Read the page.** Mark up only what a visitor can see there.
2. **Choose the most specific type:**

| Page | Type | Watch for |
|---|---|---|
| Home | Organization or a LocalBusiness subtype, WebSite | One main record with a stable `@id` |
| Location or contact | LocalBusiness subtype (Restaurant, Hotel, TravelAgency, Dentist) | Same name, address and phone as the business profile |
| Product | Product with Offer | Price, currency and availability match the page |
| Service | Service | Valid schema, but no rich result in Google |
| Article | Article or BlogPosting, with author as Person | Real author with a profile page |
| Tour | TouristTrip or Product, only as it fits | Product must be a specific thing with a price |
| Event | Event | Real date and place |
| Video | VideoObject | Thumbnail and upload date |
| Any inner page | BreadcrumbList | Matches the visible path |

3. **Check Google's page for that type** for current required fields.
4. **Write one JSON-LD block** using `@graph` when there are several items, linked by `@id`. Use full URLs, ISO dates such as `2026-12-27T09:00:00+05:30`, ISO currency codes, and phone numbers with the country code.
5. **Test:** save the page and run `python3 ${CLAUDE_SKILL_DIR}/../seo-audit/scripts/site_audit.py --html page.html --url ADDRESS`. Then have the person use Google's Rich Results Test and validator.schema.org after publishing.

## Don't

- **Mark up reviews about your own business on your own site** to get stars. Google does not show them for LocalBusiness or Organization.
- **Invent ratings,** or copy a Google or TripAdvisor rating into your markup.
- **Add FAQPage or HowTo for rich results.** Google no longer shows them. Existing FAQ markup is harmless.
- **Leave two plugins** outputting competing schema on WordPress. Find out what is there first.

Deliver the code, where to paste it on their platform, and a list of missing facts. Never fill a gap with a guess.
