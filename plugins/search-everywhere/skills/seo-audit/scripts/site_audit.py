#!/usr/bin/env python3
"""Crawl a public website politely and report search problems. Standard library only.

  python3 site_audit.py https://example.com --max-pages 30 --out report
  python3 site_audit.py https://example.com --robots-only
  python3 site_audit.py --html page.html --url https://example.com/page

Writes <out>.md and <out>.json. Reads raw HTML and never runs JavaScript.
"""
import argparse, gzip, html, json, re, sys, time
import urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict, deque
from html.parser import HTMLParser
from urllib.parse import quote, urldefrag, urljoin, urlsplit, urlunsplit
import xml.etree.ElementTree as ET

UA = "SearchEverywhereAudit/1.0"
MAX_BYTES = 5_000_000
# token -> (operator, group). Checked against vendor docs and a Nov 2026 crawler list.
BOTS = {
    "Googlebot": ("Google Search, AI Overviews, AI Mode", "search"),
    "Bingbot": ("Bing and Copilot", "search"),
    "OAI-SearchBot": ("ChatGPT search", "search"),
    "Claude-SearchBot": ("Claude search", "search"),
    "PerplexityBot": ("Perplexity", "search"),
    "Applebot": ("Apple search", "search"),
    "Amzn-SearchBot": ("Amazon search", "search"),
    "Meta-WebIndexer": ("Meta AI search", "search"),
    "MistralAI-Index": ("Mistral search", "search"),
    "DuckAssistBot": ("DuckDuckGo answers", "search"),
    "ChatGPT-User": ("ChatGPT, a user asked", "user"),
    "Claude-User": ("Claude, a user asked", "user"),
    "Perplexity-User": ("Perplexity, a user asked", "user"),
    "GPTBot": ("OpenAI training", "training"),
    "ClaudeBot": ("Anthropic training", "training"),
    "Google-Extended": ("Gemini training and grounding", "training"),
    "Applebot-Extended": ("Apple training", "training"),
    "Meta-ExternalAgent": ("Meta training", "training"),
    "CCBot": ("Common Crawl", "training"),
}
REQUIRED = {  # fields Google needs before a rich result is possible
    "BreadcrumbList": ["itemListElement"],
    "Event": ["name", "startDate", "location"],
    "JobPosting": ["title", "description", "datePosted", "hiringOrganization"],
    "Recipe": ["name", "image"],
    "VideoObject": ["name", "thumbnailUrl", "uploadDate"],
}
LOCAL = {"LocalBusiness", "Restaurant", "Hotel", "LodgingBusiness", "Store", "TravelAgency",
         "Dentist", "MedicalClinic", "ProfessionalService", "FoodEstablishment", "BeautySalon"}
SKIP_EXT = re.compile(r"\.(jpe?g|png|gif|webp|avif|svg|ico|pdf|zip|mp4|mp3|webm|css|js|json|xml|txt|woff2?|docx?|xlsx?)$", re.I)


STOP = set("a an and at by do for from guide how in is it of on or the to vs what when where why with your".split())


def topic(facts):
    """Words that carry the subject of a page, taken from its main heading."""
    return set(re.findall(r"\w+", (facts["h1"][0] if facts["h1"] else facts["title"]).lower())) - STOP


PAGED = re.compile(r"([?&](page|paged|p)=\d+|/page/\d+/?$)", re.I)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def bare(host):
    host = (host or "").lower()
    return host[4:] if host.startswith("www.") else host


def clean(url):
    """Normalise a URL so one page is one key."""
    p = urlsplit(urldefrag(url)[0])
    path = quote(p.path or "/", safe="/%:@!$&'()*+,;=~-._")
    query = quote(p.query, safe="/%:@!$&'()*+,;=~-._?")
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), path, query, ""))


def fetch(url, timeout=20, hops=6):
    """Return dict with status, final url, redirect chain, headers, body text."""
    chain, start, cur = [], time.time(), url
    host = bare(urlsplit(url).hostname)
    for _ in range(hops):
        req = urllib.request.Request(cur, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
        try:
            r = OPENER.open(req, timeout=timeout)
        except urllib.error.HTTPError as e:
            r = e
        except Exception as e:
            return {"status": 0, "url": cur, "chain": chain, "headers": {}, "body": "", "error": str(e), "secs": 0}
        status = r.status if hasattr(r, "status") else r.code
        loc = r.headers.get("Location")
        if status in (301, 302, 303, 307, 308) and loc:
            nxt = clean(urljoin(cur, loc))
            chain.append((status, nxt))
            r.close()
            if bare(urlsplit(nxt).hostname) != host or urlsplit(nxt).scheme not in ("http", "https"):
                return {"status": status, "url": nxt, "chain": chain, "headers": {}, "body": "", "offsite": True, "secs": 0}
            cur = nxt
            continue
        try:
            raw = r.read(MAX_BYTES)
            if raw[:2] == b"\x1f\x8b":
                raw = gzip.decompress(raw)
        except Exception as e:
            return {"status": 0, "url": cur, "chain": chain, "headers": {}, "body": "", "error": str(e), "secs": 0}
        cs = r.headers.get_content_charset() or "utf-8"
        try:
            body = raw.decode(cs, "replace")
        except LookupError:
            body = raw.decode("utf-8", "replace")
        return {"status": status, "url": cur, "chain": chain, "headers": {k.lower(): v for k, v in r.headers.items()},
                "body": body, "secs": round(time.time() - start, 2)}
    return {"status": 0, "url": cur, "chain": chain, "headers": {}, "body": "", "error": "redirect loop", "secs": 0}


class Robots:
    """RFC 9309 matching: the most specific agent group, then the longest rule, allow wins a tie."""

    def __init__(self, text):
        self.groups, self.sitemaps = defaultdict(list), []
        agents, in_rules = [], False
        for line in text.lstrip("\ufeff").splitlines():
            line = line.split("#", 1)[0].strip()
            if ":" not in line:
                continue
            k, v = (x.strip() for x in line.split(":", 1))
            k = k.lower()
            if k == "user-agent":
                if in_rules:
                    agents, in_rules = [], False
                agents.append(v.lower())
                self.groups[v.lower()]
            elif k in ("allow", "disallow"):
                in_rules = True
                if v:
                    for a in agents:
                        self.groups[a].append((k == "allow", v))
            elif k == "sitemap":
                self.sitemaps.append(v)

    def allowed(self, agent, url):
        p = urlsplit(url)
        path = (p.path or "/") + ("?" + p.query if p.query else "")
        rules = self.groups.get(agent.lower(), self.groups.get("*", []))
        best = (-1, True)
        for allow, pat in rules:
            rx = "".join(".*" if c == "*" else re.escape(c) for c in pat.rstrip("$"))
            if re.match(rx + ("$" if pat.endswith("$") else ""), path):
                best = max(best, (len(pat), allow))
        return best[1]


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.lang, self.meta, self.canon = "", "", {}, []
        self.heads, self.links, self.imgs, self.ld = [], [], [], []
        self.hreflang, self.text = [], []
        self.inputs, self.labels, self.fake_buttons = [], set(), 0
        self._cap, self._buf, self._skip, self._label, self._svg = None, [], 0, 0, 0

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "svg":
            self._svg += 1
        if tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "meta":
            k = (a.get("name") or a.get("property") or "").lower()
            if k and k not in self.meta:
                self.meta[k] = a.get("content", "")
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canon.append(a.get("href", ""))
            if "alternate" in rel and a.get("hreflang"):
                self.hreflang.append((a["hreflang"], a.get("href", "")))
        elif tag == "a" and a.get("href"):
            self.links.append((a["href"], a.get("rel", "").lower()))
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "label":
            self._label += 1
            if a.get("for"):
                self.labels.add(a["for"])
        elif tag in ("input", "select", "textarea"):
            if a.get("type", "").lower() not in ("hidden", "submit", "button", "reset", "image"):
                self.inputs.append((a, self._label > 0))
        elif tag in ("div", "span") and "onclick" in a and "role" not in a:
            self.fake_buttons += 1
        if tag == "script":
            self._cap = "ld" if a.get("type", "").lower() == "application/ld+json" else "skip"
            self._buf = []
        elif tag in ("style", "noscript", "template"):
            self._skip += 1
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6") or (tag == "title" and not self._svg):
            self._cap, self._buf = tag, []

    def handle_endtag(self, tag):
        if tag == "svg":
            self._svg = max(0, self._svg - 1)
        if tag == "label":
            self._label = max(0, self._label - 1)
        if tag in ("style", "noscript", "template"):
            self._skip = max(0, self._skip - 1)
        if tag == "script" and self._cap in ("ld", "skip"):
            if self._cap == "ld":
                self.ld.append("".join(self._buf))
            self._cap = None
        elif self._cap == tag:
            t = " ".join("".join(self._buf).split())
            if tag == "title":
                self.title = self.title or t
            else:
                self.heads.append((int(tag[1]), t))
            self._cap = None

    def handle_data(self, d):
        if self._cap:
            self._buf.append(d)
        if self._cap not in ("ld", "skip", "title") and not self._skip and not self._svg:
            self.text.append(d)


def ld_nodes(obj):
    if isinstance(obj, list):
        for x in obj:
            yield from ld_nodes(x)
    elif isinstance(obj, dict):
        if "@type" in obj:
            yield obj
        for v in obj.values():
            if isinstance(v, (dict, list)):
                yield from ld_nodes(v)


def analyse(url, res, robots):
    """Return (facts, issues). An issue is (severity, area, code, message, detail)."""
    p, iss, hidden = Page(), [], 0
    p.feed(res["body"])
    p.close()

    def add(sev, area, code, msg, detail=""):
        iss.append((sev, area, code, msg, detail))

    words = len(" ".join(p.text).split())
    directives = {x.strip().lower() for x in (p.meta.get("robots", "") + "," + p.meta.get("googlebot", "") + ","
                  + res["headers"].get("x-robots-tag", "")).split(",") if x.strip()}
    noindex = bool(directives & {"noindex", "none"})
    if noindex:
        add("low", "SEO", "noindex", "Page is set to noindex, so it can't appear in search. Often deliberate for tag, account and thank-you pages.")
    if "nosnippet" in directives or "max-snippet:0" in directives:
        add("high", "AIO", "nosnippet", "Snippets are blocked, which also keeps the text out of Google's AI answers.")
    if not p.title:
        add("high", "SEO", "title-missing", "No title tag.")
    elif len(p.title) > 65:
        add("low", "SXO", "title-long", "Title is likely to be cut off in results.", f"{len(p.title)} characters")
    desc = p.meta.get("description", "").strip()
    if not desc:
        add("medium", "SXO", "desc-missing", "No meta description, so Google picks its own text.")
    h1 = [t for n, t in p.heads if n == 1]
    if not h1:
        add("medium", "SEO", "h1-missing", "No H1 heading.")
    elif not any(h1):
        add("medium", "SEO", "h1-empty", "The H1 heading has no text.")
    if not p.canon:
        add("low", "SEO", "canonical-missing", "No canonical link.")
    elif len(set(p.canon)) > 1:
        add("high", "SEO", "canonical-conflict", "More than one canonical link.", ", ".join(p.canon[:3]))
    elif clean(urljoin(url, p.canon[0])).rstrip("/") != url.rstrip("/"):
        add("medium", "SEO", "canonical-other", "Canonical points to a different URL. Confirm that is intended.", p.canon[0])
    if not p.lang:
        add("medium", "SEO", "lang-missing", "The html tag has no lang attribute.")
    if "viewport" not in p.meta:
        add("high", "SXO", "viewport-missing", "No mobile viewport tag.")
    if words < 50:
        add("high", "AIO", "raw-html-empty", "Almost no text in the raw HTML. It probably needs JavaScript, which many AI crawlers do not run.", f"{words} words")
    noalt = [i.get("src", "")[:90] for i in p.imgs if "alt" not in i]
    if noalt:
        add("medium", "SEO", "alt-missing", "Images have no alt attribute.", f"{len(noalt)} of {len(p.imgs)}")
    nosize = [i for i in p.imgs if not (i.get("width") and i.get("height")) and "aspect-ratio" not in i.get("style", "")
              and not re.search(r"\babsolute\b|\bfixed\b", i.get("class", "") + " " + i.get("style", ""))]
    if nosize:
        add("low", "SXO", "img-size", "Images have no width and height in the HTML. Unless CSS reserves the space, the page can jump.", f"{len(nosize)} of {len(p.imgs)}")
    if "og:title" not in p.meta or "og:image" not in p.meta:
        add("low", "SXO", "og-missing", "Share preview tags (og:title, og:image) are incomplete.")
    unl = [a for a, wrapped in p.inputs if not wrapped and a.get("id") not in p.labels
           and not a.get("aria-label") and not a.get("aria-labelledby") and not a.get("title")]
    hint = [a for a in unl if a.get("placeholder")]
    if len(unl) > len(hint):
        add("medium", "AIO", "form-labels", "Form fields have no label, so people using screen readers and AI agents can't tell what they are.", str(len(unl) - len(hint)))
    if hint:
        add("low", "AIO", "form-placeholder", "Form fields rely on placeholder text only. It disappears while typing and is a weak label.", str(len(hint)))
    if p.fake_buttons:
        add("medium", "AIO", "fake-buttons", "Clickable div or span elements with no role. Use button or a.", str(p.fake_buttons))
    if urlsplit(url).scheme == "https" and re.search(r'<(?:img|script|iframe)[^>]+src=["\']http://', res["body"], re.I):
        add("medium", "SEO", "mixed-content", "The page loads files over insecure http.")

    if any(re.fullmatch(r"0\s?[%+]", t.strip()) for t in p.text):
        add("low", "AIO", "zero-counter", "A number reads 0 in the raw HTML. If it is an animated counter, crawlers see 0 and not the real figure.")
    types, prices = set(), set()
    seen_text = " ".join(re.findall(r"\w+", " ".join(p.text).lower()))
    for block in p.ld:
        try:
            nodes = list(ld_nodes(json.loads(block)))
        except (ValueError, RecursionError) as e:
            add("high", "SEO", "schema-broken", "Structured data is not valid JSON, so it is ignored.", str(e)[:120])
            continue
        for n in nodes:
            for f in ("price", "lowPrice", "highPrice"):
                try:
                    prices.add(float(str(n.get(f, "")).replace(",", "")))
                except ValueError:
                    pass
            ts = n["@type"] if isinstance(n["@type"], list) else [n["@type"]]
            for t in map(str, ts):
                types.add(t)
                need = [f for f in REQUIRED.get(t, []) if not n.get(f)]
                if t in LOCAL:
                    need = [f for f in ("name", "address") if not n.get(f)]
                    # A bare reference such as {"@type": "Hotel", "name": "X"} inside another node is legitimate.
                    if len(n) <= 3:
                        need = []
                if t == "Product" and len(n) > 3 and not any(n.get(f) for f in ("offers", "review", "aggregateRating")):
                    need = ["offers, review or aggregateRating"]
                if t in ("Article", "BlogPosting", "NewsArticle") and "headline" in n and not n.get("author"):
                    add("low", "GEO", "author-missing", f"{t} structured data names no author.")
                if t == "Question" and isinstance(n.get("acceptedAnswer"), dict):
                    ans = re.findall(r"\w+", re.sub(r"<[^>]+>", " ", html.unescape(str(n["acceptedAnswer"].get("text", "")))).lower())
                    if len(ans) >= 4 and " ".join(ans[:6]) not in seen_text:
                        hidden += 1
                if need:
                    add("medium", "SEO", "schema-fields", f"{t} structured data is missing fields Google needs.", ", ".join(need))
    if hidden:
        add("medium", "AEO", "faq-hidden", "Answers are in the FAQ structured data but not in the page's HTML. Show them on the page.", f"{hidden} answers")
    said = {float(x.replace(",", "")) for x in re.findall(r"(?:US\$|\$|€|£|\bUSD|\bEUR|\bGBP|\bLKR|\bRs\.?)\s?(\d[\d,]*(?:\.\d+)?)", desc)}
    if said and prices and not said & prices:
        add("medium", "SXO", "price-mismatch", "The price in the meta description is not in the structured data. Check which one is right.",
            f"description {sorted(said)}, structured data {sorted(prices)[:6]}")
    qs = [t for n, t in p.heads if n in (2, 3) and t.endswith("?")]
    facts = {"url": url, "status": res["status"], "title": p.title, "description": desc, "h1": h1,
             "words_raw_html": words, "lang": p.lang, "canonical": p.canon[:1], "noindex": noindex,
             "schema": sorted(types), "question_headings": len(qs), "hreflang": p.hreflang,
             "images": len(p.imgs), "seconds": res["secs"], "headings": p.heads[:40],
             "blocked_for": [b for b in BOTS if BOTS[b][1] == "search" and not robots.allowed(b, url)]}
    links = []
    for href, rel in p.links:
        try:
            u = urljoin(res["url"], href.strip())
            if urlsplit(u).scheme in ("http", "https"):
                links.append(clean(u))
        except ValueError:
            pass
    return facts, iss, links


def sitemap_urls(starts, host, cap=2000):
    """Return (urls, sitemaps read, errors)."""
    todo, seen, urls, errs = deque(starts), set(), [], []
    while todo and len(seen) < 25 and len(urls) < cap:
        sm = todo.popleft()
        if sm in seen or bare(urlsplit(sm).hostname) != host:
            continue
        seen.add(sm)
        r = fetch(sm)
        if r["status"] != 200:
            errs.append(f"{sm}: status {r['status']}")
            continue
        if "<!DOCTYPE" in r["body"] or "<!ENTITY" in r["body"]:
            errs.append(f"{sm}: not a sitemap (got an HTML page or a document with a DTD)")
            continue
        try:
            root = ET.fromstring(r["body"].strip().encode("utf-8"))
        except ET.ParseError as e:
            errs.append(f"{sm}: broken XML ({e})")
            continue
        locs = [e.text.strip() for e in root.findall("{*}url/{*}loc") + root.findall("{*}sitemap/{*}loc") if e.text]
        if root.tag.endswith("sitemapindex"):
            todo.extend(locs)
        else:
            urls += [clean(u) for u in locs]
    return urls[:cap], sorted(seen), errs


def bot_table(robots, url):
    return [{"bot": b, "used_for": d, "group": g, "allowed": robots.allowed(b, url)} for b, (d, g) in BOTS.items()]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("site", nargs="?")
    ap.add_argument("--max-pages", type=int, default=30)
    ap.add_argument("--delay", type=float, default=0.5, help="seconds between groups of three requests")
    ap.add_argument("--out", default="seo-audit")
    ap.add_argument("--robots-only", action="store_true")
    ap.add_argument("--html", help="check one saved HTML file instead of crawling")
    ap.add_argument("--url", help="the address the saved file belongs to")
    a = ap.parse_args()

    if a.html:
        with open(a.html, encoding="utf-8", errors="replace") as f:
            res = {"status": 200, "url": a.url or "https://example.invalid/", "headers": {}, "body": f.read(), "secs": 0}
        facts, iss, _ = analyse(clean(res["url"]), res, Robots(""))
        print(json.dumps({"page": facts, "issues": iss}, indent=2, ensure_ascii=False))
        return 0
    if not a.site:
        ap.error("give a site address, or --html FILE")

    start = clean(a.site if "://" in a.site else "https://" + a.site)
    first = fetch(start)
    if first["status"] != 200:
        print(f"Could not open {start}: status {first['status']} {first.get('error', '')} {'moved to ' + first['url'] if first.get('offsite') else ''}")
        print("This may be the site blocking this tool or a network limit here, not proof the site is down.")
        return 2
    home = first["url"]
    parts = urlsplit(home)
    host, root = bare(parts.hostname), f"{parts.scheme}://{parts.netloc}"
    rb = fetch(root + "/robots.txt")
    is_robots = rb["status"] == 200 and "<html" not in rb["body"][:500].lower()
    robots = Robots(rb["body"] if is_robots else "")
    bots = bot_table(robots, home)
    if a.robots_only:
        print(f"robots.txt status: {rb['status']}" + ("" if is_robots else " (no usable file, so everything is allowed)"))
        for b in bots:
            print(f"{'allowed' if b['allowed'] else 'BLOCKED':8} {b['group']:9} {b['bot']:20} {b['used_for']}")
        return 0

    site_iss = []
    if rb["status"] >= 500 or rb["status"] == 0:
        site_iss.append(("high", "SEO", "robots-error", "robots.txt returns a server error, which can stop Google crawling.", str(rb["status"])))
    elif not is_robots:
        site_iss.append(("low", "SEO", "robots-missing", "No usable robots.txt. Allowed, but you lose control over crawlers.", str(rb["status"])))
    for b in bots:
        if b["group"] == "search" and not b["allowed"]:
            site_iss.append(("high", "GEO", "bot-blocked", f"{b['bot']} is blocked, so {b['used_for']} can't use the home page.", ""))
    if parts.scheme == "https":
        h = fetch("http://" + parts.netloc + "/")
        if h["status"] == 200 and not h["url"].startswith("https"):
            site_iss.append(("high", "SEO", "http-open", "The http version does not redirect to https.", ""))
    else:
        site_iss.append(("high", "SEO", "no-https", "The site is not using https.", ""))

    sm_urls, sm_read, sm_err = sitemap_urls(robots.sitemaps or [root + "/sitemap.xml"], host)
    if not sm_urls:
        site_iss.append(("medium", "SEO", "sitemap-missing", "No working XML sitemap found.", "; ".join(sm_err[:2])))
    elif sm_err:
        site_iss.append(("medium", "SEO", "sitemap-error", "Part of the sitemap could not be read.", "; ".join(sm_err[:3])))
    elif not robots.sitemaps:
        site_iss.append(("low", "SEO", "sitemap-unlisted", "robots.txt does not list the sitemap.", ""))

    probe = fetch(root + "/this-page-should-not-exist-7f3a9")
    if probe["status"] == 200:
        site_iss.append(("medium", "SEO", "soft-404", "A made-up address returns 200 instead of 404, so dead pages look alive.", ""))

    # Sitemap addresses first, because the owner says those matter. Then pages found through links.
    queue, extra, seen = deque([home]), deque(sm_urls), {home}
    pages, issues, inlinks, failed, skipped = {}, {}, defaultdict(set), {}, []
    cache, taken = {home: first}, set()
    pool = ThreadPoolExecutor(3)

    def next_url():
        while queue or extra:
            if home in cache or not extra:
                u = queue.popleft()
            else:
                u = extra.popleft()
                if u in taken or bare(urlsplit(u).hostname) != host or SKIP_EXT.search(urlsplit(u).path):
                    continue
                seen.add(u)
            if u in taken:
                continue
            taken.add(u)
            if robots.allowed(UA.split("/")[0], u):
                return u
            skipped.append(u)
        return None

    def results():
        """Yield (url, response) and fetch at most three pages at once."""
        yield next_url(), cache.pop(home)
        while True:
            room = a.max_pages - len(pages) - len(failed)
            batch = [u for u in (next_url() for _ in range(min(3, room))) if u] if room > 0 else []
            if not batch:
                return
            time.sleep(a.delay)
            yield from zip(batch, pool.map(fetch, batch))

    for u, r in results():
        if u is None:
            break
        if r["status"] >= 400 or r["status"] == 0:
            failed[u] = r["status"] or r.get("error", "failed")
            continue
        if r.get("offsite") or "html" not in r["headers"].get("content-type", "html"):
            continue
        final = r["url"]
        if final != u:
            if len(r["chain"]) > 1:
                issues.setdefault(final, []).append(("medium", "SEO", "redirect-chain", "Reached through more than one redirect.", u))
            if u in sm_urls:
                issues.setdefault(final, []).append(("low", "SEO", "sitemap-redirect", "The sitemap lists an address that redirects.", u))
            inlinks[final] |= inlinks.pop(u, set())
            seen.add(final)
            if final in pages:
                continue
        try:
            facts, iss, links = analyse(final, r, robots)
        except Exception as e:  # one strange page must not end the crawl
            failed[u] = f"could not read page: {e}"
            continue
        pages[final] = facts
        issues.setdefault(final, []).extend(iss)
        for l in links:
            if bare(urlsplit(l).hostname) == host and not SKIP_EXT.search(urlsplit(l).path):
                if l != final:
                    inlinks[l].add(final)
                if l not in seen:
                    seen.add(l)
                    queue.append(l)
        print(f"[{len(pages)}/{a.max_pages}] {final}", file=sys.stderr)

    for u, st in failed.items():
        src = sorted(inlinks.get(u, []))[:3]
        sev = "high" if isinstance(st, int) else "medium"
        issues.setdefault(u, []).append((sev, "SEO", "page-failed", "Page could not be opened.",
                                         f"{st}; linked from {', '.join(src) or 'the sitemap'}"))
    for field, code, area in (("title", "title-duplicate", "SEO"), ("description", "desc-duplicate", "SXO")):
        groups = defaultdict(list)
        for u, f in pages.items():
            if f[field] and not f["noindex"] and not PAGED.search(u):
                groups[f[field]].append(u)
        for text, us in groups.items():
            if len(us) > 1:
                for u in us:
                    issues[u].append(("medium", area, code, f"Same {field} as other pages.", f"{len(us)} pages share it"))
    pool.shutdown()
    use = defaultdict(set)
    for u, f in pages.items():
        for n, t in f["headings"]:
            if n == 2 and t:
                use[t].add(u)
    sets = defaultdict(list)
    for u, f in pages.items():  # ignore headings that sit in the shared header or footer
        own = tuple(t for n, t in f["headings"] if n == 2 and t and len(use[t]) < 0.6 * len(pages))
        if len(own) >= 3:
            sets[own].append(u)
    for own, us in sets.items():
        if len(us) >= 4:
            for u in us:
                issues[u].append(("low", "GEO", "same-outline", "Several pages use exactly the same set of section headings, which can read as mass-produced.", f"{len(us)} pages: {'; '.join(own[:3])}"))
    live = [(u, topic(f)) for u, f in pages.items() if not f["noindex"] and not PAGED.search(u)
            and (not f["canonical"] or clean(urljoin(u, f["canonical"][0])).rstrip("/") == u.rstrip("/"))]
    for i, (u, a_words) in enumerate(live):
        for v, b_words in live[i + 1:]:
            small, big = sorted((a_words, b_words), key=len)
            if len(small) >= 4 and small <= big and len(small) / len(big) >= 0.55:
                issues[u].append(("medium", "SEO", "same-topic", "Two pages seem to cover the same subject and may compete. Read both, then merge or separate them.", f"and {v}"))
    if pages.get(home, {}).get("noindex"):
        site_iss.append(("high", "SEO", "home-noindex", "The home page is set to noindex, so it can't appear in search.", ""))
    complete = not queue and not any(u not in seen for u in extra)
    if complete:  # only a finished crawl can prove a page has no links to it
        for u in pages:
            if u != home and not inlinks.get(u):
                issues[u].append(("medium", "SEO", "orphan", "No crawled page links to this page.", ""))
    for u in sm_urls:
        if u in pages and pages[u]["noindex"]:
            issues[u].append(("high", "SEO", "sitemap-noindex", "The sitemap asks Google to index this page, but the page says noindex.", ""))

    order = {"high": 0, "medium": 1, "low": 2}
    grouped = {}
    for u, lst in [(root, site_iss)] + list(issues.items()):
        for sev, area, code, msg, det in lst:
            g = grouped.setdefault((order[sev], area, code, msg), {"severity": sev, "area": area, "code": code, "message": msg, "where": []})
            if {"url": u, "detail": det} not in g["where"]:
                g["where"].append({"url": u, "detail": det})
    found = [grouped[k] for k in sorted(grouped, key=lambda k: (k[0], -len(grouped[k]["where"]), k[1:]))]
    data = {"site": root, "date": time.strftime("%Y-%m-%d"), "pages_checked": len(pages), "crawl_complete": complete,
            "sitemap_urls": len(sm_urls), "sitemaps": sm_read, "skipped_by_robots": skipped,
            "bots": bots, "issues": found, "pages": list(pages.values())}
    with open(a.out + ".json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    n = defaultdict(int)
    for i in found:
        n[i["severity"]] += 1
    md = [f"# Site check: {root}", "",
          f"{data['date']}. {len(pages)} pages checked{'' if complete else ' (page limit reached, the site has more)'}. "
          f"{len(sm_urls)} addresses in the sitemap.", "",
          f"Problems found: {n['high']} high, {n['medium']} medium, {n['low']} low.", ""]
    for i in found:
        md.append(f"## [{i['severity']}] {i['area']}: {i['message']}")
        for w in i["where"][:8]:
            md.append(f"- {w['url']}" + (f" ({w['detail']})" if w["detail"] else ""))
        if len(i["where"]) > 8:
            md.append(f"- and {len(i['where']) - 8} more, listed in the JSON file")
        md.append("")
    md += ["## Crawlers on the home page (from robots.txt only)", "", "| Bot | Used for | Group | Allowed |", "|---|---|---|---|"]
    md += [f"| {b['bot']} | {b['used_for']} | {b['group']} | {'yes' if b['allowed'] else 'no'} |" for b in bots]
    md += ["", "## Not checked", "", "Rankings, backlinks, Search Console data, Core Web Vitals, JavaScript-rendered content, "
           "and whether a firewall or CDN blocks bots that robots.txt allows."]
    with open(a.out + ".md", "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print(f"Wrote {a.out}.md and {a.out}.json: {len(pages)} pages, {n['high']} high, {n['medium']} medium, {n['low']} low.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
