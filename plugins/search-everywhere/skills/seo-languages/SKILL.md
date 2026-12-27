---
name: seo-languages
description: Set up a site for several languages or countries, covering hreflang, URL structure, translation and local keywords. Use for multilingual SEO, Sinhala, Tamil and English versions, international SEO, hreflang errors or targeting tourists by country.
---

# Languages and countries

Read `${CLAUDE_SKILL_DIR}/../seo-start/references/house-rules.md` first.

1. **Is a version worth it?** Check that people search in that language and that the business can answer them in it. One good language beats three thin ones.
2. **Language or country?** Language: `/si/`, `/ta/`, `/de/`. Countries with different prices or law: `/en-gb/`. Subfolders are the simplest. Don't switch language automatically by IP, because visitors and crawlers get stuck. Offer a visible switcher with normal links.
3. **Research again in each language.** Don't translate keywords. In Sri Lanka, compare English, Sinhala script, Tamil script and romanised spelling in live results. Often a page in one script can naturally mention the common romanised name.
4. **Translate for people.** Machine translation needs review by a fluent person. Adapt currency, examples, measurements and proof. Translate titles, alt text, menus and buttons too.
5. **hreflang.** Every version lists itself and all others, and each points back:

```html
<link rel="alternate" hreflang="en" href="https://example.com/tours/">
<link rel="alternate" hreflang="si" href="https://example.com/si/tours/">
<link rel="alternate" hreflang="ta" href="https://example.com/ta/tours/">
<link rel="alternate" hreflang="x-default" href="https://example.com/tours/">
```

   Use valid codes: `en-GB`, not `en-UK`. Each version's canonical is itself, not the English page. Set `<html lang>` to match. The audit JSON lists the hreflang tags found on each page.
6. **Fonts and speed.** Sinhala and Tamil web fonts can be heavy. Load only what is used and test line breaks on a phone.

Deliver the URL map, the tags, keywords by language with their source, and which pages to translate first. Start with pages that sell. Recommend a native reader check any text you wrote.
