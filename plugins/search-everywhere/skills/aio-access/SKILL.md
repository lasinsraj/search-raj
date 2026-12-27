---
name: aio-access
description: Check and set which AI and search crawlers can read a site through robots.txt, snippets, firewall and JavaScript. Use for GPTBot, OAI-SearchBot, ClaudeBot, Google-Extended, llms.txt, blocking AI training, "can ChatGPT read my site".
---

# Crawler and AI access

Read `house-rules.md` and `search-facts.md` in `${CLAUDE_SKILL_DIR}/../seo-start/references/` first.

## Check

```bash
python3 ${CLAUDE_SKILL_DIR}/../seo-audit/scripts/site_audit.py https://SITE --robots-only
```

Then check what robots.txt can't show:

1. **Firewall or CDN.** Cloudflare and hosts may block AI bots even when robots.txt allows them. Ask the owner to look at the bot settings and server logs. Copying a bot's name in a test request proves little, because good firewalls check the IP address.
2. **Raw HTML.** Main text, prices and links should be in the first HTML response. If the audit shows almost no words, recommend server rendering or pre-rendering. Google runs JavaScript, but many AI crawlers don't.
3. **Snippet rules.** `nosnippet` and `max-snippet:0` keep text out of Google's AI answers.
4. **Search Console control.** Settings for Search generative AI should be on "include", unless the owner wants out.

## Let the owner decide

| Kind | Examples | Blocking means |
|---|---|---|
| Search | Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot | You leave that engine's answers |
| A user asked | ChatGPT-User, Claude-User, Perplexity-User | Some ignore robots.txt, since a person made the request |
| Training | GPTBot, ClaudeBot, Google-Extended, CCBot, Applebot-Extended | Content isn't used for future training. Search visibility continues |

Most businesses that want customers should allow search and user bots. Training is a matter of principle, so ask. Publishers who sell content may choose differently.

Example that allows search and refuses training:

```text
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
User-agent: CCBot
User-agent: Applebot-Extended
Disallow: /

User-agent: *
Disallow: /cart/
Disallow: /account/

Sitemap: https://example.com/sitemap.xml
```

A bot with its own group ignores the `*` group. Repeat any private paths there. Never use robots.txt to hide secrets, because the file is public. Google-Extended affects Gemini, not AI Overviews.

**llms.txt:** Google doesn't use it, and a study of 137,000 sites found 97% of the files were never requested. Skip it, unless the site has developer documentation for coding tools.

Deliver the current state, the exact new file, what changes for each engine, and a re-check after 24 hours or more. Show the full file and get approval before it goes live. One wrong line can remove a site from Google.
