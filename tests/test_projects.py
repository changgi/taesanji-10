# -*- coding: utf-8 -*-
"""tests/test_projects.py — 허브 데이터(data/projects.json)와 페이지 규격 단위 시험."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))
PROJECTS = DATA["projects"]

SLUGS = [
    "malro-sincheongseo", "gonggae-panjeong", "binjanjigi-pyeonji", "jumal-girokgwan",
    "pyeeop-han-jang", "uigyeonseo-doumi", "dongne-yeonyeok", "gyosil-jilmunpan",
    "gage-radio", "minwon-annae-mun",
]


class TestProjectsData(unittest.TestCase):
    def test_count_and_order(self):
        self.assertEqual(len(PROJECTS), 10)
        self.assertEqual([p["n"] for p in PROJECTS], list(range(1, 11)))
        self.assertEqual([p["slug"] for p in PROJECTS], SLUGS)

    def test_titles_have_number_and_are_unique(self):
        titles = [p["title"] for p in PROJECTS]
        self.assertEqual(len(set(titles)), 10)
        for p in PROJECTS:
            self.assertRegex(p["title"], r"\d", p["slug"])
            self.assertTrue(p["subtitle"].strip(), p["slug"])
            self.assertTrue(p["title"].strip() and len(p["title"]) >= 12, p["slug"])

    def test_hook_and_person(self):
        for p in PROJECTS:
            self.assertGreaterEqual(len(p["hook"]), 20, p["slug"])
            self.assertTrue(p["person"].strip(), p["slug"])
            self.assertTrue(p["groupLabel"].strip(), p["slug"])

    def test_stats_before_after(self):
        for p in PROJECTS:
            self.assertGreaterEqual(len(p["stats"]), 2, p["slug"])
            arrows = [s for s in p["stats"] if "→" in s["value"]]
            self.assertGreaterEqual(len(arrows), 1, p["slug"])
            for s in p["stats"]:
                self.assertTrue(s["label"].strip() and s["value"].strip(), p["slug"])

    def test_links(self):
        for p in PROJECTS:
            self.assertEqual(p["live"], f"https://changgi.github.io/{p['slug']}/")
            self.assertEqual(p["repo"], f"https://github.com/changgi/{p['slug']}")
            self.assertTrue(p["live"].startswith("https://"))

    def test_scenario_line_mentions_measurement(self):
        for p in PROJECTS:
            self.assertTrue(p["scenario"].strip(), p["slug"])
            self.assertRegex(p["scenario"], r"\d", p["slug"])

    def test_groups_cover_all(self):
        ids = {g["id"] for g in DATA["groups"]}
        self.assertEqual(ids, {"all", "record", "smallbiz", "care"})
        used = {p["group"] for p in PROJECTS}
        self.assertEqual(used, {"record", "smallbiz", "care"})
        counts = {g: sum(1 for p in PROJECTS if p["group"] == g) for g in used}
        self.assertEqual(counts, {"record": 4, "smallbiz": 2, "care": 4})

    def test_meta_disclaimer(self):
        self.assertEqual(DATA["meta"]["basis"], "가상 시나리오 실측 · 시간 모델")
        self.assertIn("가상 시나리오", DATA["meta"]["note"])
        self.assertEqual(DATA["meta"]["live"], "https://changgi.github.io/taesanji-10/")


class TestPageRules(unittest.TestCase):
    def test_no_innerhtml_in_js(self):
        for js in (ROOT / "app").glob("*.js"):
            text = js.read_text(encoding="utf-8")
            self.assertNotIn("innerHTML", text, js.name)
            self.assertNotIn("outerHTML", text, js.name)
            self.assertNotIn("document.write", text, js.name)
            self.assertIsNone(re.search(r"\bev[a]l\s*\(", text), js.name)

    def test_index_head(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertEqual(html.count("<h1"), 1)
        self.assertIn('<html lang="ko">', html)
        self.assertIn('name="viewport"', html)
        self.assertIn('rel="canonical" href="https://changgi.github.io/taesanji-10/"', html)
        self.assertIn('property="og:image" content="https://changgi.github.io/taesanji-10/docs/screenshots/og-cover.png"', html)
        self.assertIn("가상 시나리오 실측 · 시간 모델", html)
        self.assertIn("<footer", html)

    def test_css_rules(self):
        css = (ROOT / "app" / "styles.css").read_text(encoding="utf-8")
        self.assertIn(":focus-visible", css)
        self.assertIn("prefers-reduced-motion", css)
        self.assertIn("touch-action: manipulation", css)
        self.assertNotRegex(css, r"transition(-property)?\s*:[^;}]*\ball\b")
        self.assertIn("overflow-x: clip", css)

    def test_external_requests_zero(self):
        for p in list((ROOT / "app").glob("*")) + [ROOT / "index.html"]:
            if p.suffix not in (".js", ".css", ".html"):
                continue
            text = p.read_text(encoding="utf-8")
            # 허브는 10개 프로젝트 링크만 밖으로 나간다(열지 않는 링크 href). 스크립트의 fetch 는 상대 경로만.
            self.assertNotRegex(text, r"fetch\(\s*[\"']https?://")
            self.assertNotRegex(text, r"XMLHttpRequest|WebSocket|sendBeacon")


if __name__ == "__main__":
    unittest.main()
