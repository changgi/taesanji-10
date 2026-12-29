#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_doc_sync.py — data/projects.json ↔ README·index.html 수치·링크 대조.

    python3 scripts/verify_doc_sync.py --gate
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gate", action="store_true")
    args = ap.parse_args()

    data = json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))
    projects = data["projects"]
    meta = data["meta"]
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    index = (ROOT / "index.html").read_text(encoding="utf-8")

    checks = []

    def chk(name, ok, detail=""):
        checks.append((name, bool(ok), detail))

    chk("projects_10", len(projects) == 10, f"{len(projects)}건")

    # 1) README 표: 10개 제목 전부가 「…」 로 들어 있는가
    rows = re.findall(r"^\|\s*(\d+)\s*\|\s*「(.+?)」\s*\|", readme, re.M)
    chk("readme_rows", len(rows) == 10, f"{len(rows)}행")
    for p in projects:
        chk(f"readme_title_{p['n']}", f"「{p['title']} — {p['subtitle']}」" in readme, p["slug"])
        chk(f"readme_live_{p['n']}", p["live"] in readme, p["slug"])
        for s in p["stats"]:
            chk(f"readme_stat_{p['n']}_{s['label']}", s["value"] in readme, f"{p['slug']} {s['value']}")

    # 2) index.html meta: canonical·og:url == meta.live
    chk("canonical", f'rel="canonical" href="{meta["live"]}"' in index, meta["live"])
    chk("og_url", f'property="og:url" content="{meta["live"]}"' in index)
    chk("og_image", f"{meta['live']}docs/screenshots/og-cover.png" in index)
    chk("basis_phrase", meta["basis"] in index and meta["basis"] in readme, meta["basis"])
    chk("disclaimer_index", "실사용자 수" in index and "가상 시나리오" in index)
    chk("disclaimer_readme", "실사용자 수" in readme and "가상 시나리오" in readme)

    # 3) 요약 수치(index) == 데이터
    chk("summary_10", ">10<" in index.replace(" ", ""), "10")
    chk("summary_10_10", "10 / 10" in index)

    passed = sum(1 for _, ok, _ in checks if ok)
    failed = [c for c in checks if not c[1]]
    for name, ok, detail in checks:
        if not ok:
            print(f"FAIL  {name} — {detail}")
    print(f"문서-수치 대조: {passed}/{len(checks)} 통과 · 어긋남 {len(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
