---
name: aio-agent-ready
description: Make a website usable by AI agents that browse, fill forms and book for people, which also improves accessibility. Use for agent-ready sites, AI agents, WebMCP, accessibility tree, form labels or "can an AI book on my site".
---

# Ready for AI agents

Read `house-rules.md` and `search-facts.md` in `${CLAUDE_SKILL_DIR}/../seo-start/references/` first.

Agents read screenshots, the HTML and the accessibility tree. What helps them also helps people who use a keyboard or screen reader, so the work pays off now.

1. **Choose the task that matters:** book, buy, ask for a quote, check a price.
2. **Try it** with only the keyboard. Then look at the accessibility tree in the browser's developer tools. Could you finish without seeing the page? Never submit a real order or booking in a test. Stop before the last step.
3. **Check:**

| Check | Good |
|---|---|
| Buttons and links | Real `<button>` and `<a href>`, not a clickable `<div>` |
| Names | "Book Yala safari", not "Click here" or an icon with no name |
| Fields | Visible `<label for>`, right input type, `autocomplete` |
| Errors | Written in text beside the field |
| Size | Easy to tap. Google's agent guide says over 8 px, but aim for 24 px or more for people |
| Layout | Buttons stay in one place, nothing invisible lies on top |
| Facts | Price, stock, dates and conditions in text, not only in an image or PDF |
| Pop-ups | Can be closed by keyboard, don't block the task |
| Final step | Clear summary, and the person confirms any payment |

4. **Contact fallback.** Phone, WhatsApp and email as real links (`tel:`, `https://wa.me/`, `mailto:`).
5. **CAPTCHA.** Protect forms from spam, but use the lightest check that works.
6. **New standards.** WebMCP lets a site offer named actions to agents. It is still a proposal, so suggest it only to teams with developers who want to experiment. Any action exposed needs the same permission checks as the normal form.

Deliver the point where the task breaks, fixes with before-and-after code, and a test script the owner can repeat. The audit tool finds unlabelled fields and clickable divs: see seo-audit.
