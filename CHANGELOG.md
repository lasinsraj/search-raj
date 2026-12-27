# Changelog

This project follows [Semantic Versioning](https://semver.org/).

## 1.2.0 - 2026-12-27

Changes from the first full report on a live site with 192 pages.

- The site checker reads sitemap pages first and fetches three at a time, so large sites finish sooner.
- New checks: FAQ answers missing from the page, price in the description that differs from the schema, articles with no author, counters that read 0, identical heading sets.
- Fixed: noindex is high only on the home page or a page listed in the sitemap.
- Fixed: images positioned to fill a box are no longer reported for missing size.
- Clearer steps in `seo-audit`, `search-report` and `sxo-speed`.

## 1.1.0 - 2026-12-27

- New skill `seo-travel` for tours, activities, hotels and homestays.
- New script `gsc_report.py` reads Search Console exports: searches seen but not clicked, searches close to page one, pages that lost or gained clicks.
- New script `compare_audits.py` shows what was fixed and what is new between two audits.
- The site checker now flags pages that seem to cover the same subject.
- Fixed: a deliberate noindex on an inner page was reported as high. It is now medium, and only a noindex home page is high.
- Fixed: page 2 and later of a list no longer count as duplicate titles or descriptions.
- Added a sample report.

## 1.0.0 - 2026-12-27

- First release: 29 skills for SEO, GEO, AEO, AIO and SXO.
- `site_audit.py`, a site checker that needs only Python.
- `visibility.py`, a summary tool for AI answer logs.
- Search facts checked on 27 December 2026, with sources.
