#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_og.py — 공유 카드(OG 이미지 1200×630)를 Chromium 으로 그려 docs/screenshots/og-cover.png 로 저장한다.

    LD_LIBRARY_PATH=<chromium libs> python3 scripts/make_og.py
"""
from __future__ import annotations

import json
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "screenshots" / "og-cover.png"

HTML = """<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body { width: 1200px; height: 630px; background: #fbf7ef; color: #1c2622;
  font-family: "Noto Sans CJK KR", "Noto Sans KR", sans-serif; padding: 48px 64px 40px;
  display: flex; flex-direction: column; justify-content: space-between;
  border-left: 22px solid #b4532a; }
.eyebrow { display: inline-block; background: #1f3a32; color: #f7f1e3; font-weight: 800; font-size: 24px;
  padding: 8px 18px; border-radius: 999px; letter-spacing: .02em; width: fit-content; }
h1 { font-family: "Noto Serif CJK KR", "Noto Serif KR", serif; font-size: 64px; line-height: 1.22; letter-spacing: -.02em; margin-top: 22px; }
h1 em { font-style: normal; color: #b4532a; }
.sub { font-size: 28px; font-weight: 700; color: #2c5347; margin-top: 14px; }
.nums { display: flex; gap: 10px; margin-top: 22px; flex-wrap: wrap; }
.num { background: #fffdf8; border: 2px solid #d6cab4; border-radius: 14px; padding: 8px 16px; font-size: 22px; font-weight: 800; color: #1f3a32; }
.foot { display: flex; justify-content: space-between; font-size: 22px; color: #44514b; font-weight: 700; }
</style></head><body>
<div>
  <div class="eyebrow">2026 「AI 불씨」 타산지석 · 10호 통합 허브</div>
  <h1>AI 불씨에서 우린 <em>10가지 도구</em></h1>
  <p class="sub">사람 하나 · 전→후 숫자 하나 · 라이브 링크 하나 — 한 화면에</p>
  <div class="nums">
    <span class="num">01 신청서 40→6분</span><span class="num">02 공개판정 240→3분</span>
    <span class="num">03 빈칸 30→3분</span><span class="num">04 기록관 30.1→0.5분</span>
    <span class="num">05 폐업 45→4분</span><span class="num">06 의견서 40→4.2분</span>
    <span class="num">07 연혁 30→3분</span><span class="num">08 질문 90→3분</span>
    <span class="num">09 라디오 30초</span><span class="num">10 민원 180→10분</span>
  </div>
</div>
<div class="foot"><span>changgi.github.io/taesanji-10</span><span>가상 시나리오 실측 · 시간 모델 — 실사용자 수 아님</span></div>
</body></html>"""


def main() -> int:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    data = json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))
    if len(data["projects"]) != 10:
        raise AssertionError(len(data["projects"]))
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu"])
        pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        pg.set_content(HTML, wait_until="load")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
        b.close()
    print("wrote", OUT, OUT.stat().st_size, "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
