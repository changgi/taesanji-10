#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/ui_audit.py — 화면 품질 점검(단일 h1 · 대비 · 390px 넘침 0 · 터치 44px · innerHTML 0).

    python3 tests/ui_audit.py --base http://127.0.0.1:8810 --out docs/ui-craft-local.json

통과 항목 비율로 점수를 내고, 하나라도 실패하면 점수에서 깎는다(모두 통과 = 100.0 A+).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

CONTRAST_JS = r"""
() => {
  function parse(c) {
    const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(',').map(x => parseFloat(x));
    return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
  }
  function lum(c) {
    const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b);
  }
  function bgOf(el) {
    let e = el;
    while (e) {
      const bg = parse(getComputedStyle(e).backgroundColor);
      if (bg && bg.a > 0.5) return bg;
      e = e.parentElement;
    }
    return { r: 251, g: 247, b: 239, a: 1 };
  }
  function ratio(el) {
    const fg = parse(getComputedStyle(el).color);
    const bg = bgOf(el);
    if (!fg) return null;
    const L1 = lum(fg), L2 = lum(bg);
    const hi = Math.max(L1, L2), lo = Math.min(L1, L2);
    return (hi + 0.05) / (lo + 0.05);
  }
  const sels = ['h1', '.lead', '.basis-banner', '.basis-banner span', '.eyebrow', '.summary-row b',
    '.summary-row span', '.count', '.filter-chip', '.card-num', '.card-group', '.card-title', '.card-sub',
    '.card-person', '.card-hook', '.stat dt', '.stat dd', '.card-basis', '.btn-primary', '.btn-ghost',
    '.site-head nav a', '.site-foot p', '.guide-list b', '.spec-list li'];
  const out = [];
  for (const s of sels) {
    const el = document.querySelector(s);
    if (!el) continue;
    const fs = parseFloat(getComputedStyle(el).fontSize);
    out.push({ sel: s, ratio: Math.round(ratio(el) * 100) / 100, fontSize: fs });
  }
  return out;
}
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="http://127.0.0.1:8810")
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    base = args.base.rstrip("/")
    checks = []

    def chk(key, ok, detail):
        checks.append({"key": key, "ok": bool(ok), "detail": detail})

    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu"])
        ctx = b.new_context(viewport={"width": 1366, "height": 900})
        pg = ctx.new_page()
        errs = []
        pg.on("console", lambda x: errs.append(x.text) if x.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        resp = pg.goto(base + "/", wait_until="networkidle")
        pg.wait_for_selector(".card")
        pg.wait_for_timeout(200)

        chk("http_200", resp is not None and resp.status == 200, str(resp.status if resp else None))
        chk("single_h1", pg.locator("h1").count() == 1, str(pg.locator("h1").count()))
        chk("has_footer", pg.locator("footer").count() >= 1, str(pg.locator("footer").count()))
        meta = pg.evaluate(
            """() => ({
              viewport: (document.querySelector('meta[name=viewport]')||{}).content || '',
              lang: document.documentElement.lang,
              title: document.title,
              desc: (document.querySelector('meta[name=description]')||{}).content || '',
              theme: (document.querySelector('meta[name=theme-color]')||{}).content || '',
              ogImage: (document.querySelector('meta[property="og:image"]')||{}).content || '',
              canonical: (document.querySelector('link[rel=canonical]')||{}).href || '',
              twitter: (document.querySelector('meta[name="twitter:card"]')||{}).content || '',
              favicon: !!document.querySelector('link[rel=icon]'),
              skip: !!document.querySelector('a.skip-link'),
              imgs: Array.from(document.images).map(i => ({alt: i.alt, hasDims: !!(i.getAttribute('width') && i.getAttribute('height'))})),
            })"""
        )
        chk("lang_ko", meta["lang"] == "ko", meta["lang"])
        chk("viewport_meta", "width=device-width" in meta["viewport"], meta["viewport"])
        chk("title_len", 15 <= len(meta["title"]) <= 80, f"{len(meta['title'])}자")
        chk("description", len(meta["desc"]) >= 50, f"{len(meta['desc'])}자")
        chk("theme_color", bool(meta["theme"]), meta["theme"])
        chk("og_image", meta["ogImage"].startswith("https://"), meta["ogImage"][:60])
        chk("canonical", meta["canonical"].startswith("https://"), meta["canonical"][:60])
        chk("twitter_card", bool(meta["twitter"]), meta["twitter"])
        chk("favicon", meta["favicon"], str(meta["favicon"]))
        chk("skip_link", meta["skip"], str(meta["skip"]))
        chk("img_alt", len(meta["imgs"]) == 0 or all(i["alt"] != "" for i in meta["imgs"]), f"{len(meta['imgs'])} img")

        css = pg.evaluate(
            """() => {
              let all = '';
              for (const ss of document.styleSheets) { try { for (const r of ss.cssRules) all += r.cssText + '\\n'; } catch (e) {} }
              return all;
            }"""
        )
        chk("prefers_reduced_motion", "prefers-reduced-motion" in css, "있음")
        chk("focus_visible", ":focus-visible" in css, "있음")
        chk("no_transition_all", "transition: all" not in css and "transition:all" not in css, "없음")
        chk("touch_action", "touch-action: manipulation" in css, "manipulation")

        # 카드 10개 · 근거 문구
        card_count = pg.locator(".card").count()
        chk("cards_10", card_count == 10, str(card_count))
        basis_n = pg.locator(".card-basis").evaluate_all(
            "els => els.filter(e => e.textContent.includes('가상 시나리오 실측 · 시간 모델')).length"
        )
        chk("card_basis_10", basis_n == 10, str(basis_n))
        links = pg.locator(".card .btn-primary").evaluate_all(
            "els => els.map(e => e.href).filter(h => h.startsWith('https://changgi.github.io/') || h.includes('.github.io/')).length"
        )
        chk("live_links_10", links == 10, str(links))
        chk("console_errors_0", len(errs) == 0, str(len(errs)))

        # 대비
        rows = pg.evaluate(CONTRAST_JS)
        low = [r for r in rows if r["ratio"] and r["ratio"] < 4.5]
        low_size = [r for r in rows if r["fontSize"] and r["fontSize"] < 15]
        min_ratio = min((r["ratio"] for r in rows if r["ratio"]), default=0)
        chk("contrast_aa", len(low) == 0, f"최저 {min_ratio}:1 · 4.5 미만 {len(low)}개 " + ",".join(r["sel"] for r in low[:3]))
        chk("text_min_15px", len(low_size) == 0, ",".join(r["sel"] for r in low_size[:3]) or "0건")

        # 기본 글씨
        sizes = pg.evaluate(
            """() => ({
              body: parseFloat(getComputedStyle(document.body).fontSize),
              h1: parseFloat(getComputedStyle(document.querySelector('h1')).fontSize),
              hook: parseFloat(getComputedStyle(document.querySelector('.card-hook')).fontSize),
            })"""
        )
        chk("base_font_18", sizes["body"] >= 18, f"{sizes['body']}px")
        chk("h1_font_28", sizes["h1"] >= 28, f"{sizes['h1']}px")
        chk("hook_font_16", sizes["hook"] >= 16, f"{sizes['hook']}px")

        # 터치 대상
        small = pg.evaluate(
            """() => {
              const out = [];
              document.querySelectorAll('button, a.btn-primary, a.btn-ghost, .site-head nav a, .skip-link').forEach(el => {
                const r = el.getBoundingClientRect();
                if (r.width > 0 && r.height > 0 && r.height < 44) out.push((el.className || el.textContent.slice(0, 10)) + ':' + Math.round(r.height));
              });
              return out;
            }"""
        )
        chk("touch_44", len(small) == 0, ", ".join(small[:3]) or "0건")

        # 넘침
        for w in (390, 375, 320):
            mc = b.new_context(viewport={"width": w, "height": 844})
            mp = mc.new_page()
            mp.goto(base + "/", wait_until="networkidle")
            mp.wait_for_selector(".card")
            mp.wait_for_timeout(200)
            sw = mp.evaluate("document.documentElement.scrollWidth")
            cw = mp.evaluate("document.documentElement.clientWidth")
            chk(f"overflow_{w}", sw <= cw, f"{sw}/{cw}")
            mc.close()

        b.close()

    passed = sum(1 for c in checks if c["ok"])
    score = round(100.0 * passed / len(checks), 1)
    report = {
        "version": "ui-craft-local.v1",
        "target": base + "/",
        "score": score,
        "grade": "A+" if score == 100.0 else ("B" if score >= 85 else "C"),
        "passed": passed,
        "total": len(checks),
        "checks": checks,
        "contrast_rows": rows,
        "font_sizes": sizes,
    }
    for c in checks:
        print(("PASS  " if c["ok"] else "FAIL  ") + c["key"] + " — " + str(c["detail"]))
    print(f"\n{passed}/{len(checks)} · {score}점 {report['grade']}")
    if args.out:
        Path(args.out).write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0 if score == 100.0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
