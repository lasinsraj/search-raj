---
name: seo-shop
description: Improve an online shop in search and AI shopping, covering product pages, category pages, filters, Merchant Center feeds and stock. Use for ecommerce SEO, Shopify or WooCommerce SEO, product descriptions, "online shop eka", free listings.
---

# Online shops

Read `house-rules.md` and `search-facts.md` in `${CLAUDE_SKILL_DIR}/../seo-start/references/` first.

1. **Category pages first.** They match "buy X" searches. Give each a clear name, products near the top, a few useful buying sentences, filters people use, and links to close categories.
2. **Product pages.** Exact name with brand and model, price, stock, sizes, materials, delivery cost and time, returns, own photos, honest limits, real reviews. A missing price is one of the strongest reasons AI systems skip a product in tests. Rewrite the supplier's text for best sellers first.
3. **Product data.** Set up Merchant Center and free listings where available. Feed, page and schema must show the same price and stock. Include brand and GTIN when they exist. Never make up a GTIN.
4. **Variants.** One page for all colours and sizes is the usual choice. Give a variant its own URL only when people search for it.
5. **Filters.** Sort and filter links can create thousands of URLs. Decide which combinations deserve a page. Keep the others from being crawled, and choose one method: robots.txt to stop crawling, or noindex to remove. Google can't see a noindex on a page it isn't allowed to crawl.
6. **Out of stock.** Temporary: keep the page, show the date, offer alternatives. Gone for good: redirect to a true replacement, or return 404 or 410.
7. **Paging.** Real links to page 2, 3 and so on. Each page is its own canonical, not page 1.

Platform notes:
- **Shopify:** products can appear under several collection URLs. Check that internal links use the main `/products/` address.
- **WooCommerce:** check tag, attribute and archive pages for thin duplicates.

Deliver the ten products or categories to fix first, ranked by sales and margin when known, finished copy for the first ones, and feed or schema errors with fixes. Add seo-schema for Product markup and sxo-convert for checkout.
