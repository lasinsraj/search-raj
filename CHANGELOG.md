# Changelog

This project follows [Semantic Versioning](https://semver.org/).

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
