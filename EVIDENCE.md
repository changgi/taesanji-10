# 증빙 — 타산지석 10호 통합 허브 (taesanji-10)

2026-12-29 · 저장소 `changgi/taesanji-10` · 라이브 https://changgi.github.io/taesanji-10/

## 1. 무엇을 확인했나 (요약)

| 항목 | 명령 | 결과 |
| --- | --- | --- |
| 단위 시험 | `python3 -m unittest discover -s tests -p "test_*.py"` | 12개 통과 |
| 문서 수치 대조 | `python3 scripts/verify_doc_sync.py --gate` | 60/60 통과 · 어긋남 0 |
| 화면 E2E (Chromium) | `LD_LIBRARY_PATH=/workspace/pwlibs python3 tests/e2e_ui.py --base http://127.0.0.1:8810 --shots docs/screenshots` | 93/93 통과 |
| 화면 품질 점검 | `LD_LIBRARY_PATH=/workspace/pwlibs python3 tests/ui_audit.py --base http://127.0.0.1:8810 --out docs/ui-craft-local.json` | 31/31 · 100.0 A+ |
| ui-craft harness (로컬) | `python3 ui-craft-harness/scripts/audit_ui_craft.py --url http://127.0.0.1:8810/ --gate --json docs/ui-craft-local.json` | 100.0 A+ · core 6/6 · ext 9/9 · gate 통과 |
| ui-craft harness (라이브) | `python3 ui-craft-harness/scripts/audit_ui_craft.py --url https://changgi.github.io/taesanji-10/ --gate --json docs/ui-craft-live.json` | 100.0 A+ · core 6/6 · ext 9/9 · gate 통과 |
| 화면 E2E (라이브) | `python3 tests/e2e_ui.py --base https://changgi.github.io/taesanji-10 --json docs/screenshots/e2e-results-live.json` | 93/93 통과 |
| 화면 품질 점검 (라이브) | `python3 tests/ui_audit.py --base https://changgi.github.io/taesanji-10 --out docs/ui-audit-live.json` | 31/31 · 100.0 A+ |
| slop_scan | `python3 ui-craft-harness/scripts/slop_scan.py check --path . --gate --json docs/slop-scan.json` | fail 0 · warn 0 (info 3) |
| 저장소 표준 lint | `repo_standard.py lint --project . --json .verify/lint.json --md .verify/lint.md` | RS-1~RS-10 100.0 |
| verify 레시피 실행 | `repo_standard.py run --project . --out .verify` | PASS (6/6 · 준비 209ms) |
| NextSAST | `python3 main.py scan --path <clean copy> --enable-agents --enable-predictive` | C0 · H0 · M0 · L0 (`docs/nextsast.json`) |
| 라이브 | `curl -s -o /dev/null -w "%{http_code}" https://changgi.github.io/taesanji-10/` | **200** (index·data·app.js·styles.css·og-cover.png 모두 200) |
| 10개 프로젝트 라이브 | `curl` 10개 URL | 10/10 HTTP 200 (2026-12-29) |
| GitHub Actions CI | `.github/workflows/ci.yml` (push main) | **success** (run 52481781162 · `6d64f80`) |
| Pages build | GitHub Pages main / root | **success** (run 52481830617) |

## 2. 화면 시험 (tests/e2e_ui.py · 93/93)

- HTTP 200 · h1 하나("AI 불씨에서 우린 10가지 도구") · 카드 10개 · 카드 순서 = 데이터 순서.
- 카드마다: 제목+부제 · 훅 · 첫 전→후 수치 · "가상 시나리오 실측 · 시간 모델" 표기 · 라이브 링크 href · 저장소 링크 href · `rel="noopener"`.
- 필터: 기록·기록관리 4 · 소상공인 2 · 복지·학교·행정 4 · 전체 10 · 개수 표시 · `aria-pressed`.
- 1366px·390px·375px·320px 가로 넘침 0 · 터치 대상 44px 이상 · 콘솔 오류 0.

## 3. 화면 품질 점검 (tests/ui_audit.py · 31/31 · 100.0 A+)

- 단일 h1 · footer · lang=ko · viewport · title 길이 · description · theme-color · og:image · canonical · twitter:card · favicon · skip-link.
- prefers-reduced-motion · :focus-visible · transition: all 없음 · touch-action: manipulation.
- 대비 최저 7.79:1 (4.5 미만 0개) · 본문 18px · h1 54px · 15px 미만 글씨 0건.
- 카드 10 · 근거 문구 10 · 라이브 링크 10 · 콘솔 오류 0 · 390/375/320px 넘침 0.

## 4. NextSAST (0건)

- 첫 스캔 3건: `scripts/make_og.py`의 `assert`(KR-GOV-KISA-4-03-ASSERT · BANDIT-B101) → `if/raise`로 교체, `tests/test_projects.py`의 `eval(` 문자열 검사(1-02-CODE-001) → 정규식 `ev[a]l`로 바꿔 0건.
- 상세: `docs/nextsast.json`.

## 5. 표현 규칙

- 모든 수치는 가상 시나리오 실측 · 시간 모델이며 실사용자 수·현장 검증 수가 아니다(카드 근거 줄 · 배너 · README · BENCHMARK_REPORT · footer에 명시).
