import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from equestrian_log.core import analyze, demo, grafico_svg
from equestrian_log.web import PAGE
from equestrian_log.cli import health, make_server
ROOT = os.path.join(os.path.dirname(__file__), "..")
class Core(unittest.TestCase):
    def test_demo_numbers(self):
        r = demo()
        self.assertEqual(r["weekly_min"], 176); self.assertEqual(r["load_week"], 296)
        self.assertAlmostEqual(r["care_pct"], 87.5); self.assertEqual(r["recommendation"], "balanced")
    def test_more_rest(self):
        r = analyze({"walk_min": 30, "trot_min": 40, "canter_min": 20, "sessions_week": 6, "care_done": 8, "rest_days": 0})
        self.assertEqual(r["recommendation"], "more_rest")
    def test_more_care_and_clamp(self):
        r = analyze({"care_done": 99})
        self.assertEqual(r["care_pct"], 100)
        self.assertEqual(analyze({"care_done": 3})["recommendation"], "more_care")
    def test_grafico_deterministic_palette(self):
        self.assertEqual(grafico_svg(), grafico_svg()); self.assertIn("#fb923c", grafico_svg())
    def test_i18n_keys_equal(self):
        m = re.search(r"const I18N = (\{.*\});\nconst FIELDS", PAGE, re.S)
        d = json.loads(m.group(1))
        self.assertEqual(set(d), {"en", "pt", "es"})
        self.assertEqual(set(d["en"]), set(d["pt"])); self.assertEqual(set(d["en"]), set(d["es"]))
        self.assertIn("localStorage", PAGE); self.assertIn('data-lang="pt"', PAGE)
    def test_readmes_link(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            txt = open(os.path.join(ROOT, f), encoding="utf-8").read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"): self.assertIn(other, txt)
            self.assertIn("assets/demo.gif", txt)
    def test_health_and_server(self):
        self.assertEqual(health(), {"ok": True, "agente": "ara1766", "porta": 17660})
        srv = make_server(0); port = srv.server_address[1]
        th = threading.Thread(target=srv.serve_forever, daemon=True); th.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health", timeout=5) as resp:
                self.assertTrue(json.load(resp)["ok"])
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/log",
                data=json.dumps({}).encode(), headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=5) as resp:
                self.assertIn("metrics", json.load(resp))
        finally: srv.shutdown()
if __name__ == "__main__": unittest.main()
