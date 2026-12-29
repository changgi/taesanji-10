#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/e2e_ui.py — 타산지석 10호 허브 화면을 실제 Chromium 으로 몰고 확인한다.

    python3 tests/e2e_ui.py --base http://127.0.0.1:8810 [--shots docs/screenshots] [--json out.json]
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))
PROJECTS = DATA["projects"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=os.environ.get("BASE", "http://127.0.0.1:8810"))
    ap.add_argument("--shots", default="")
    ap.add_argument("--json", default="")
    args = ap.parse_args()
    base = args.base.rstrip("/")
    shots = Path(args.shots) if args.shots else None
    if shots:
        shots.mkdir(parents=True, exist_ok=True)

    checks = []

    def note(ok, name, detail=""):
        checks.append({"name": name, "ok": bool(ok), "detail": str(detail)})
        print(("PASS  " if ok else "FAIL  ") + name + (f" — {detail}" if detail != "" else ""))

    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu"])
        ctx = b.new_context(viewport={"width": 1366, "height": 900})
        page = ctx.new_page()
        errs = []
        page.on("console", lambda x: errs.append(x.text) if x.type == "error" else None)
        page.on("pageerror", lambda e: errs.append(str(e)))

        resp = page.goto(base + "/", wait_until="networkidle")
        page.wait_for_selector(".card")
        page.wait_for_timeout(200)

        note(resp is not None and resp.status == 200, "HTTP 200", resp.status if resp else None)
        note(page.locator("h1").count() == 1, "h1 하나")
        note("AI 불씨에서 우린 10가지 도구" in page.locator("h1").inner_text(), "h1 제목")

        cards = page.locator(".card")
        note(cards.count() == 10, "카드 10개", cards.count())

        slugs = cards.evaluate_all("els => els.map(e => e.getAttribute('data-slug'))")
        note(slugs == [p["slug"] for p in PROJECTS], "카드 순서 = 데이터 순서")

        for i, pr in enumerate(PROJECTS):
            card = cards.nth(i)
            title_txt = card.locator(".card-title").inner_text()
            note(pr["title"] in title_txt and pr["subtitle"] in title_txt, f"카드 {pr['n']} 제목")
            note(pr["hook"] in card.inner_text(), f"카드 {pr['n']} 훅")
            note(pr["stats"][0]["value"] in card.inner_text(), f"카드 {pr['n']} 전→후 수치")
            note("가상 시나리오 실측 · 시간 모델" in card.inner_text(), f"카드 {pr['n']} 실측 표기")
            live = card.locator(".btn-primary").get_attribute("href")
            note(live == pr["live"], f"카드 {pr['n']} 라이브 링크")
            repo = card.locator(".btn-ghost").get_attribute("href")
            note(repo == pr["repo"], f"카드 {pr['n']} 저장소 링크")
            note(card.locator(".btn-primary").get_attribute("rel") == "noopener", f"카드 {pr['n']} rel=noopener")

        note("10개 중 10개" in page.locator("#project-count").inner_text(), "처음 개수 표시")

        if shots:
            page.screenshot(path=str(shots / "01-desktop-hero.png"))
            page.locator("#projects").scroll_into_view_if_needed()
            page.wait_for_timeout(150)
            page.screenshot(path=str(shots / "02-desktop-cards.png"))
            page.screenshot(path=str(shots / "03-desktop-full.png"), full_page=True)

        # 필터
        page.get_by_role("button", name="기록·기록관리").click()
        page.wait_for_timeout(150)
        visible = page.locator(".card:visible").count()
        note(visible == 4, "필터 기록·기록관리 = 4", visible)
        note("10개 중 4개" in page.locator("#project-count").inner_text(), "개수 표시 4")
        note(page.get_by_role("button", name="기록·기록관리").get_attribute("aria-pressed") == "true", "aria-pressed")

        page.get_by_role("button", name="소상공인").click()
        page.wait_for_timeout(150)
        note(page.locator(".card:visible").count() == 2, "필터 소상공인 = 2", page.locator(".card:visible").count())

        page.get_by_role("button", name="복지·학교·행정").click()
        page.wait_for_timeout(150)
        note(page.locator(".card:visible").count() == 4, "필터 복지·학교·행정 = 4", page.locator(".card:visible").count())

        page.get_by_role("button", name="전체").click()
        page.wait_for_timeout(150)
        note(page.locator(".card:visible").count() == 10, "필터 전체 = 10", page.locator(".card:visible").count())

        note(len(errs) == 0, "콘솔 오류 0", errs[:2])
        sw = page.evaluate("document.documentElement.scrollWidth")
        cw = page.evaluate("document.documentElement.clientWidth")
        note(sw <= cw, "1366px 넘침 0", f"{sw}/{cw}")

        # 모바일 390 · 375 · 320
        for w in (390, 375, 320):
            mc = b.new_context(viewport={"width": w, "height": 844}, device_scale_factor=2)
            mp = mc.new_page()
            merrs = []
            mp.on("console", lambda x: merrs.append(x.text) if x.type == "error" else None)
            mp.on("pageerror", lambda e: merrs.append(str(e)))
            mp.goto(base + "/", wait_until="networkidle")
            mp.wait_for_selector(".card")
            mp.wait_for_timeout(200)
            sw = mp.evaluate("document.documentElement.scrollWidth")
            cw = mp.evaluate("document.documentElement.clientWidth")
            note(sw <= cw, f"{w}px 가로 넘침 0", f"{sw}/{cw}")
            small = mp.evaluate(
                """() => Array.from(document.querySelectorAll('button, a.btn-primary, a.btn-ghost, .site-head nav a')).filter(function(e){var r=e.getBoundingClientRect(); return r.width>0 && r.height<44;}).length"""
            )
            note(small == 0, f"{w}px 터치 대상 ≥44px", small)
            note(len(merrs) == 0, f"{w}px 콘솔 오류 0", merrs[:2])
            if w == 390 and shots:
                mp.screenshot(path=str(shots / "04-mobile-390-top.png"))
                mp.screenshot(path=str(shots / "05-mobile-390-full.png"), full_page=True)
            mc.close()

        b.close()

    passed = sum(1 for c in checks if c["ok"])
    print(f"\n{passed}/{len(checks)} 통과")
    if args.json:
        Path(args.json).write_text(json.dumps({"passed": passed, "total": len(checks), "checks": checks}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
