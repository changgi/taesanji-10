---
name: verify
description: "taesanji-10(타산지석 10호 통합 허브)이 실제로 동작하는지 E2E로 확인한다. 구문 검사 → 로컬 정적 서버 실행 → 화면·자산 200 → 단위 시험·문서 수치 대조 → 수치 목표 비교. 시험만으로 통과라고 말하지 않는다."
---

# verify — 실제로 돌려서 확인한다

변경을 끝냈다고 말하기 전에 이 스킬을 쓴다. 절차와 수치는 같은 폴더의 `verify.recipe.json` 에 있다.

## 규칙

1. 레시피의 `build`(구문 검사) → `launch`(`python3 -m http.server 8810 --bind 127.0.0.1`) → `checks` 순서대로 **실제로 실행**한다. 단위 시험만으로 대신하지 않는다.
2. 한 번에 돌리려면 저장소 뿌리에서:
   `python3 <툴킷>/skills/agentic-repo-standard/scripts/repo_standard.py run --project . --out .verify`
3. **건너뜀(skip)은 통과가 아니다.** 서버가 안 떴거나(200 없음) 확인 명령을 못 돌렸으면 FAIL 로 보고한다.
4. `budgets` 의 숫자 목표를 넘으면 FAIL 이다 — `ready_ms` 는 실행 → health(200)까지 잰 ms 와 비교한다. `ci_p90_minutes` 처럼 관문이 직접 재지 못하는 목표는 «못 잼(N/A)» 으로 남기고 통과로 세지 않는다.
5. 실패하면 고치고 `checks` 를 다시 돌린다. 결과는 `.verify/verify-report.json` · `.verify/verify-report.md` 에 남는다.
   레시피의 확인 명령은 셸 없이(shlex) 실행되므로 파이프(`|`)·리다이렉트를 쓰지 않는다.
6. 브라우저(Chromium)가 있는 환경이면 화면 E2E(`python3 tests/e2e_ui.py --base http://127.0.0.1:8810`)와 화면 품질 점검(`python3 tests/ui_audit.py --base http://127.0.0.1:8810 --out docs/ui-craft-local.json`)도 돌린다. 레시피의 필수 확인은 아니다(Chromium 이 없는 CI 에서도 레시피는 통과해야 하므로).

## 이 저장소의 확인 항목

| 이름 | 명령 | 통과 조건 |
| --- | --- | --- |
| `index-200` | `python3 scripts/check_http.py http://127.0.0.1:8810/ 200` | `HTTP 200` |
| `css-200` | `python3 scripts/check_http.py http://127.0.0.1:8810/app/styles.css 200` | `HTTP 200` |
| `js-200` | `python3 scripts/check_http.py http://127.0.0.1:8810/app/app.js 200` | `HTTP 200` |
| `projects-10` | `python3 scripts/check_http.py http://127.0.0.1:8810/data/projects.json projects 10` | `projects 10` |
| `unit-tests` | `python3 -m unittest discover -s tests -p test_*.py` | exit 0 · `OK` |
| `doc-sync` | `python3 scripts/verify_doc_sync.py --gate` | exit 0 · `어긋남 0` |

## 수치 목표

- `ready_ms` 1500 — 로컬 `http.server` 기동 실측은 수백 ms 안팎이라 여유를 둔 선.
- `ci_p90_minutes` 10 — `.github/workflows/ci.yml` 의 `timeout-minutes: 10` 이자 관측된 CI 실행의 여유 한도.
