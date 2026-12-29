# BENCHMARK_REPORT — 타산지석 10호 통합 허브 (taesanji-10)

2026-12-29 · 모든 수치는 **가상 시나리오 실측 · 시간 모델**이며 실사용자 수·현장 검증 수가 아니다.

## 1. 이 허브가 보여 주는 10개 수치

카드의 숫자는 각 프로젝트 저장소의 `BENCHMARK_REPORT.md`에서 옮긴 요약이다. 허브는 새 숫자를 만들지 않고 `data/projects.json`에 옮겨 적은 뒤 `scripts/verify_doc_sync.py --gate`로 README·index.html과 대조한다.

| # | 슬러그 | 실측 시나리오(각 저장소) | 전→후 대표 수치 | 시간 모델 |
| --- | --- | --- | --- | --- |
| 1 | `malro-sincheongseo` | 가상 어르신 6명 × 말투 4종 · 24건 · 7회 반복 | 반려 사유 156건 → 0건 · 24 / 24 | 40분 → 6분 |
| 2 | `gonggae-panjeong` | 가상 문서 32케이스 · 7회 반복 | 판정 정확도 40.6% → 100% · 근거 31.2% → 100% | 240분 → 3분 |
| 3 | `binjanjigi-pyeonji` | 가상 편지 3통 · 빈칸 12곳 · 7회 반복 | top-3 0% → 100% · top-1 75.0% | 30분 → 3분 |
| 4 | `jumal-girokgwan` | 내부 시나리오 24건 · 채널 43곳 · 7회 반복 | F1 0.233 → 1.000 · 정확 24 / 24 | 30.1분 → 0.5분 |
| 5 | `pyeeop-han-jang` | 내부 시나리오 20건 · 조건 조합 36개 중 20개 | 빠진 단계 44/136 → 0 · 서류 121/206 → 0 | 45분 → 4분 |
| 6 | `uigyeonseo-doumi` | 내부 시나리오 24건 · 유형 6 × 변형 4 | 문단 72/120 → 120/120 · 금지 표현 60건 → 0건 | 40분 → 4.2분 |
| 7 | `dongne-yeonyeok` | 3개 동네 × 10건 = 30개 사건 | 출처 누락 0건 · 30개 사건 | 30분 → 3분 |
| 8 | `gyosil-jilmunpan` | 합성 질문 200개 · 정답 묶음 44개 · 30회 반복 | 분류 0.425 → 0.995 · 상위 10개가 질문 32% | 90분 → 3분 |
| 9 | `gage-radio` | MusicFast 1,117곡 · 시나리오 24개 · 7회 반복 | 필터 적합률 7.6% → 100% · 24 / 24 | 12곡 도출 중앙 0.158 ms |
| 10 | `minwon-annae-mun` | 가상 통화 100건 · 50회 반복 | 분류 40% → 100% · 반복 7종 75 / 100통 | 180분 → 10분 |

## 2. 정의

- **Before**: 같은 가상 시나리오를 앱 없이 손으로 처리했을 때를 각 저장소가 정한 규칙으로 잰 값(예: 종이 양식 그대로 적기, 낱말 그대로 찾기).
- **After**: 그 앱의 엔진으로 같은 시나리오를 처리했을 때의 값.
- **시간 모델**: 항목당 몇 초라는 가정(예: 항목당 60초 → 6초)으로 계산한 모델값. 스톱워치 실측이 아니다.
- **가상 시나리오**: 인물·편지·통화·문서는 저장소가 만든 가상 샘플이며 실제 개인정보가 아니다.

## 3. 허브 자체의 실측 (이 저장소)

| 항목 | 값 | 근거 |
| --- | --- | --- |
| 카드 수 | 10개 (데이터 `projects` 10건) | `tests/test_projects.py` 12/12 · `tests/e2e_ui.py` 93/93 |
| 라이브 링크 10개 href = `https://changgi.github.io/<slug>/` | 10/10 | `tests/e2e_ui.py` |
| 그룹 거르기 | 기록·기록관리 4 · 소상공인 2 · 복지·학교·행정 4 · 전체 10 | `tests/e2e_ui.py` |
| ui-craft (harness) | **100.0 A+** (core 6/6 · extended 9/9 · gate 통과) | `docs/ui-craft-local.json` |
| 화면 품질 점검 | 31/31 · 100.0 A+ · 대비 최저 7.79:1 | `docs/ui-audit-local.json` |
| 390px · 375px · 320px 가로 넘침 | 0px (3/3) | `tests/ui_audit.py` · `tests/e2e_ui.py` |
| `innerHTML` · `outerHTML` · `document.write` · `eval` 사용 | 0 | `tests/test_projects.py` 정적 검사 |
| slop_scan (Unslop 9단계) | fail 0 · warn 0 (info 3: 알약 반지름) | `docs/slop-scan.json` |
| `agentic-repo-standard` lint | **100.0** (RS-1~RS-10) | `.verify/lint.json` |
| NextSAST | **0건** (C0 · H0 · M0 · L0) | `docs/nextsast.json` |
| verify 레시피 | 6/6 OK · 준비 시간 209ms (목표 1500ms) | `.verify/verify-report.json` |
| CI (gitleaks 포함) | success | `.github/workflows/ci.yml` · `EVIDENCE.md` |

## 4. 한계

- 허브의 수치는 10개 저장소가 각자 잰 가상 시나리오 실측의 요약이다. 허브가 그 측정을 다시 수행하지는 않는다(원 측정은 각 저장소의 `scripts/benchmark.*`).
- 시간 모델은 가정에 기댄 값이며 실사용 시간이 아니다. 실사용자 수·현장 검증 수는 없다.
- 10개 라이브 URL의 HTTP 200은 2026-12-29 확인 기준이다.
