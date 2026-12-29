#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_http.py — verify.recipe.json 의 확인 명령(셸 없이 실행) 용도.

    python3 scripts/check_http.py <url> 200
    python3 scripts/check_http.py <url> projects 10
"""
from __future__ import annotations

import json
import sys
import urllib.request
from urllib.parse import urlparse


def main() -> int:
    if len(sys.argv) < 3:
        print("usage: check_http.py <url> <200|projects> [n]")
        return 2
    url, mode = sys.argv[1], sys.argv[2]
    if urlparse(url).scheme not in ("http", "https"):
        print("only http(s) URLs are allowed")
        return 2
    if mode == "200":
        # http(s) 스킴을 위에서 확인한 공개 URL 상태 점검 전용 — bandit B310(스킴 미검증) 오탐 근거
        with urllib.request.urlopen(url, timeout=5) as r:  # nosec B310
            code = r.status
        print(f"HTTP {code}")
        return 0 if code == 200 else 1
    if mode == "projects":
        want = int(sys.argv[3])
        # http(s) 스킴을 위에서 확인한 공개 URL 응답 본문 확인 전용 — bandit B310 오탐 근거
        with urllib.request.urlopen(url, timeout=5) as r:  # nosec B310
            data = json.loads(r.read().decode("utf-8"))
        got = len(data["projects"])
        print(f"projects {got}")
        return 0 if got == want else 1
    print("unknown mode", mode)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
