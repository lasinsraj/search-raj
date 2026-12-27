---
name: geo-entity
description: Make search engines and AI understand exactly who a business or person is and fix wrong facts about them. Use for knowledge panel, entity SEO, About page, E-E-A-T, author pages, sameAs, brand name confusion or "ChatGPT says wrong things about us".
---

# Identity and trust

Read `house-rules.md` and `search-facts.md` in `${CLAUDE_SKILL_DIR}/../seo-start/references/` first.

1. **Write the one true record:** official name, other spellings, what it is, where, since when, who runs it, registration or licence, services, contact, official profiles.
2. **Test it.** Search the name in Google and ask two or three AI tools who it is. Note confusion with similar names, old addresses, and invented facts.
3. **Fix the home source.** The About page states the record in plain sentences near the top. Add named people with real experience, a real address, policies, and links to official registers. Contact details appear in text, not only in an image.
4. **Connect it.** Organization or LocalBusiness schema with a stable `@id`, and `sameAs` links to official profiles only. Each profile links back to the site.
5. **Correct other sites.** Find where each wrong fact lives. Update profiles you own, then ask others politely with proof. Models may repeat an old fact for months. Search-based answers usually change sooner.
6. **People.** For health, money, law and safety topics, name the author and reviewer, give real qualifications and link to proof. Never invent an expert.

## E-E-A-T without the myths

Experience, expertise, authoritativeness and trust are how Google's human raters are asked to judge pages. There is no E-E-A-T score to raise. Ask instead: would a careful stranger, reading this page, know who is behind it and why to believe them?

**Knowledge panel:** nobody can order one. It follows from consistent facts in independent sources. If one exists, claim it and suggest corrections there. Don't pay for a Wikipedia page.

Deliver the record, finished About page text, schema, a table of wrong facts (where, what, fix, who), and what to re-test in a month.
