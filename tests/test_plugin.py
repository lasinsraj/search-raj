import functools, http.server, json, re, subprocess, sys, tempfile, threading, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "search-everywhere"
SKILLS = PLUGIN / "skills"
AUDIT = SKILLS / "seo-audit/scripts/site_audit.py"
VIS = SKILLS / "geo-visibility-check/scripts/visibility.py"
sys.path.insert(0, str(AUDIT.parent))
import site_audit  # noqa: E402


class Skills(unittest.TestCase):
    def test_every_skill_is_well_formed(self):
        names = {p.name for p in SKILLS.iterdir() if p.is_dir()}
        self.assertEqual(len(names), 30)
        for n in names:
            with self.subTest(n):
                text = (SKILLS / n / "SKILL.md").read_text(encoding="utf-8")
                self.assertTrue(text.startswith(f"---\nname: {n}\ndescription: "))
                desc = re.search(r"^description: (.*)$", text, re.M).group(1)
                self.assertLess(len(desc), 400)
                for ref in re.findall(r"\b(?:seo|geo|aeo|aio|sxo)-[a-z-]+", text):
                    self.assertIn(ref, names)
                for path in re.findall(r"\$\{CLAUDE_SKILL_DIR\}/([\w./-]+)", text):
                    self.assertTrue((SKILLS / n / path.rstrip(".")).exists(), path)


class Robots(unittest.TestCase):
    def test_longest_rule_wins_and_groups_do_not_inherit(self):
        r = site_audit.Robots("User-agent: *\nDisallow: /p/\nAllow: /p/ok\nDisallow: /*.pdf$\n\n"
                              "User-agent: GPTBot\nUser-agent: CCBot\nDisallow: /\n\nUser-agent: Bingbot\nDisallow:\n")
        u = "https://e.com"
        self.assertFalse(r.allowed("Googlebot", u + "/p/x"))
        self.assertTrue(r.allowed("Googlebot", u + "/p/ok"))
        self.assertFalse(r.allowed("Googlebot", u + "/a.pdf"))
        self.assertTrue(r.allowed("Googlebot", u + "/a.pdf?x"))
        self.assertFalse(r.allowed("CCBot", u + "/"))
        self.assertTrue(r.allowed("Bingbot", u + "/p/x"))


class PageChecks(unittest.TestCase):
    def codes(self, body, desc=""):
        res = {"status": 200, "url": "https://e.com/", "headers": {}, "secs": 0,
               "body": f'<html lang="en"><head><title>T</title><meta name="description" content="{desc}"></head><body>{body}</body></html>'}
        return {i[2] for i in site_audit.analyse("https://e.com/", res, site_audit.Robots(""))[1]}

    def test_faq_answer_must_be_on_the_page(self):
        ld = ('<script type="application/ld+json">{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":"Q",'
              '"acceptedAnswer":{"@type":"Answer","text":"<p>We don&#39;t charge for young children.</p>"}}]}</script>')
        self.assertIn("faq-hidden", self.codes(ld))
        self.assertNotIn("faq-hidden", self.codes(ld + "<p>We don&#39;t charge for <b>young</b> children.</p>"))

    def test_price_mismatch(self):
        ld = '<script type="application/ld+json">{"@type":"Offer","price":"45.00"}</script>'
        self.assertIn("price-mismatch", self.codes(ld, "Tours from $60"))
        self.assertNotIn("price-mismatch", self.codes(ld, "Tours from $45"))
        self.assertNotIn("price-mismatch", self.codes("", "Tours from $60"))

    def test_small_checks(self):
        self.assertIn("zero-counter", self.codes("<b>0%</b>"))
        self.assertNotIn("zero-counter", self.codes("<b>10%</b>"))
        self.assertIn("img-size", self.codes("<img alt='' src=a>"))
        self.assertNotIn("img-size", self.codes("<img alt='' src=a class='absolute inset-0'>"))
        art = '<script type="application/ld+json">{"@type":"BlogPosting","headline":"h"%s}</script>'
        self.assertIn("author-missing", self.codes(art % ""))
        self.assertNotIn("author-missing", self.codes(art % ',"author":{"name":"A"}'))


class Crawl(unittest.TestCase):
    def test_finds_planted_problems(self):
        with tempfile.TemporaryDirectory() as tmp:
            class H(http.server.SimpleHTTPRequestHandler):
                def log_message(self, *a): pass

                def do_GET(self):
                    base = f"http://127.0.0.1:{self.server.server_port}"
                    text = {"/robots.txt": f"User-agent: *\nDisallow: /private/\n\nUser-agent: OAI-SearchBot\nDisallow: /\n\nSitemap: {base}/sitemap.xml\n",
                            "/sitemap.xml": '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                            f"<url><loc>{base}/a/</loc></url><url><loc>{base}/orphan/</loc></url></urlset>"}.get(self.path)
                    if text is None:
                        return super().do_GET()
                    self.send_response(200)
                    self.send_header("Content-Type", "text/plain")
                    self.end_headers()
                    self.wfile.write(text.encode())

            srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(ROOT / "tests/site")))
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            try:
                run = subprocess.run([sys.executable, str(AUDIT), f"http://127.0.0.1:{srv.server_port}", "--delay", "0", "--out", tmp + "/r"],
                                     capture_output=True, text=True, timeout=60, env={"no_proxy": "*", "PATH": "/usr/bin:/bin"})
            finally:
                srv.shutdown()
                srv.server_close()
            self.assertEqual(run.returncode, 0, run.stderr)
            data = json.loads(Path(tmp, "r.json").read_text(encoding="utf-8"))
        codes = {i["code"] for i in data["issues"]}
        for want in ("noindex", "page-failed", "schema-broken", "schema-fields", "title-duplicate", "orphan",
                     "sitemap-noindex", "bot-blocked", "alt-missing", "form-labels", "fake-buttons", "h1-empty"):
            self.assertIn(want, codes)
        self.assertEqual(data["pages_checked"], 4)
        self.assertEqual(len(data["skipped_by_robots"]), 1)
        self.assertEqual({p["title"] for p in data["pages"]}, {"Home", "Same"})


class Reports(unittest.TestCase):
    def run_script(self, path, *args):
        return subprocess.run([sys.executable, str(SKILLS / path), *map(str, args)], capture_output=True, text=True, check=True).stdout

    def test_compare_separates_fixed_from_not_checked(self):
        def audit(pages, probs):
            return json.dumps({"site": "https://e.com", "date": "d", "pages_checked": len(pages), "pages": [{"url": u} for u in pages],
                               "issues": [{"code": c, "severity": "high", "message": c, "where": [{"url": u, "detail": ""}]} for c, u in probs]})
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp, "a.json"), Path(tmp, "b.json")
            a.write_text(audit("abc", [("x", "a"), ("x", "b"), ("y", "c")]))
            b.write_text(audit("abd", [("x", "b"), ("z", "a"), ("z", "d")]))
            out = self.run_script("seo-audit/scripts/compare_audits.py", a, b)
        for line in ("| Fixed | 1 |", "checked before | 1 |", "| Still there | 1 |", "first time | 1 |", "unknown | 1 |"):
            self.assertIn(line, out)

    def test_search_console_export(self):
        head = "Top queries,Clicks,Impressions,CTR,Position\n"
        rows = "".join(f"q{i},100,1000,10%,3.{i}\n" for i in range(6))
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp, "a.csv"), Path(tmp, "b.csv")
            a.write_text(head + rows + '"bad, title",2,"2,000",0.1%,3.2\nnear,3,900,0.3%,11.0\n')
            b.write_text(head + rows + '"bad, title",9,"2,000",0.5%,3.2\n')
            out = self.run_script("search-report/scripts/gsc_report.py", a, "--previous", b)
        self.assertIn("| bad, title | 2,000 | 2 | 3.2 | 0.1% | 10.0% |", out)
        self.assertIn("| near | 900 | 3 | 11.0 |", out)
        self.assertIn("| bad, title | -7 |", out)

    def test_paged_lists_are_not_duplicates(self):
        for u in ("https://e.com/blog?page=2", "https://e.com/blog/page/3/"):
            self.assertTrue(site_audit.PAGED.search(u))
        self.assertFalse(site_audit.PAGED.search("https://e.com/landing-page"))


class Visibility(unittest.TestCase):
    def test_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp, "l.csv")
            f.write_text("engine,prompt,brand_mentioned,site_cited\nChatGPT,p1,yes,no\nChatGPT,p2,no,no\n", encoding="utf-8")
            out = subprocess.run([sys.executable, str(VIS), str(f), "--brand", "A"], capture_output=True, text=True, check=True).stdout
        self.assertIn("50% (1/2", out)
        self.assertIn("never appears (1 of 2)", out)


if __name__ == "__main__":
    unittest.main()
