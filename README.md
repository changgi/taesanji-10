# 타산지석 10호 — AI 불씨에서 우린 10가지 도구

> 2026 「AI 불씨」 본선작 33편의 제목·형식을 거울 삼아 같은 날 만든 정적 웹 도구 10개의 통합 허브.
> 카드마다 사람 하나, 전→후 숫자 하나, 라이브 링크 하나가 있고, 모든 수치는 **가상 시나리오 실측 · 시간 모델**입니다(실사용자 수·현장 검증 수 아님).

- 라이브: https://changgi.github.io/taesanji-10/
- 저장소: https://github.com/changgi/taesanji-10
- 실측 정의·표: `BENCHMARK_REPORT.md` · 검증 명령: `EVIDENCE.md` · 보안 스캔: `docs/nextsast.json`

## 한눈에 — 10개 프로젝트

| # | 제목(사람 + 숫자 + 전→후) | 대상 1인 | 전→후 실측(가상 시나리오 · 시간 모델) | 라이브 |
| --- | --- | --- | --- | --- |
| 1 | 「세 번 반려되던 어르신 신청서, 40분을 6분으로 — 말로 쓰는 신청서」 | 78세 어르신 · 동행 복지사 | 반려 사유 156건 → 0건 · 24 / 24 · 40분 → 6분 | https://changgi.github.io/malro-sincheongseo/ |
| 2 | 「기록연구사가 4시간 씨름하던 공개 판정, 3분에 — 공개판정 길잡이」 | 공공기관 기록연구사 | 판정 정확도 40.6% → 100% · 근거 제시 31.2% → 100% · 240분 → 3분 | https://changgi.github.io/gonggae-panjeong/ |
| 3 | 「30년 묵은 한글 편지의 빈칸 12자, 3분에 읽다 — 빈칸지기」 | 70대 후손 · 향토사학자 | top-3 재현율 0% → 100% · top-1 정답 75.0% (9/12) · 30분 → 3분 | https://changgi.github.io/binjanjigi-pyeonji/ |
| 4 | 「내 고향 43개 기록관, 이번 주말 어디부터 — 주말 기록관 지도」 | 주말에 고향 내려가는 직장인 | 검색 F1 0.233 → 1.000 · 질문 24건 정확 0 / 24 → 24 / 24 · 30.1분 → 0.5분 | https://changgi.github.io/jumal-girokgwan/ |
| 5 | 「폐업 8단계, 3단계에서 다들 멈춘다 — 폐업 한 장」 | 10년째 치킨집 사장님 | 빠진 단계 44/136 → 0 · 빠진 서류 121/206 → 0 · 45분 → 4분 | https://changgi.github.io/pyeeop-han-jang/ |
| 6 | 「선생님의 40분 의견서, 5분에 — 의견서 도우미」 | 고교 담임 · 생활지도 교사 | 문단 72/120 → 120/120 · 금지 표현 잔존 60건 → 0건 · 40분 → 4.2분 | https://changgi.github.io/uigyeonseo-doumi/ |
| 7 | 「이사 온 동네 1978년 건물의 세 가지 이야기 — 동네 연혁 3분」 | 이사 온 30대 부부 | 출처 누락 0/30건 · 30개 사건 · 30분 → 3분 | https://changgi.github.io/dongne-yeonyeok/ |
| 8 | 「90분 강의, 질문 200개를 3분에 — 교실 질문판」 | 대학 · 연수 강사 | 분류 정확도 0.425 → 0.995 · 상위 10개가 질문 32% · 90분 → 3분 | https://changgi.github.io/gyosil-jilmunpan/ |
| 9 | 「1,100곡 중 우리 가게 12곡, 30초에 — 가게 라디오」 | 동네 카페 사장님 | 필터 적합률 7.6% → 100% · 24 / 24 · 0.158 ms | https://changgi.github.io/gage-radio/ |
| 10 | 「주민센터 전화 100통의 절반, 같은 질문이었다 — 민원 안내문」 | 주민센터 창구 담당 | 분류 정확도 40% → 100% · 반복 질문 7종 75 / 100통 · 180분 → 10분 | https://changgi.github.io/minwon-annae-mun/ |

## 숫자 읽는 법

- **전→후 숫자** — 같은 가상 시나리오를 앱 없이 손으로 했을 때(Before)와 이 앱으로 했을 때(After)를 같은 규칙으로 잰 값. 시나리오 수는 각 카드 아래 줄(`data/projects.json`의 `scenario`)에 있다.
- **시간 모델** — 항목당 몇 초라는 가정으로 계산한 모델값(예: 항목당 60초 → 6초). 스톱워치로 잰 실사용 시간이 아니다.
- **가상 시나리오 실측** — 인물·편지·통화·문서는 모두 가상 샘플. 실제 개인정보·실제 민원 기록 없음.
- 숫자의 출처는 각 저장소의 `BENCHMARK_REPORT.md` · `EVIDENCE.md` · `docs/nextsast.json`.

## 구조

```
index.html               허브 화면 (GitHub Pages main / root)
app/styles.css           디자인 토큰·컴포넌트
app/app.js               data/projects.json을 DOM API로만 그린다(innerHTML 0)
data/projects.json       10개 프로젝트의 제목·훅·실측 수치·링크 (유일한 데이터 원천)
scripts/check_http.py    verify.recipe.json 확인 명령
scripts/verify_doc_sync.py  README·index.html 수치 ↔ data/projects.json 대조
scripts/make_og.py       공유 카드 1200×630 → docs/screenshots/og-cover.png
tests/test_projects.py   단위 시험 (데이터·규격)
tests/e2e_ui.py          Chromium 화면 시험
tests/ui_audit.py        화면 품질 점검(단일 h1 · 대비 · 390px 넘침 0 · 터치 44px)
docs/PRODUCT.md · DESIGN.md(루트) · docs/SECURITY.md · docs/WEEKLY_MAINTENANCE.md
.claude/skills/verify/   verify 스킬 + verify.recipe.json
```

## 빠른 명령

```bash
python3 -m unittest discover -s tests -p "test_*.py"   # 단위 시험
python3 scripts/verify_doc_sync.py --gate              # 문서 수치 대조
python3 -m http.server 8810 --bind 127.0.0.1           # 로컬에서 화면 열기
LD_LIBRARY_PATH=/workspace/pwlibs python3 tests/e2e_ui.py --base http://127.0.0.1:8810 --shots docs/screenshots
LD_LIBRARY_PATH=/workspace/pwlibs python3 tests/ui_audit.py --base http://127.0.0.1:8810 --out docs/ui-craft-local.json
LD_LIBRARY_PATH=/workspace/pwlibs python3 scripts/make_og.py   # 공유 카드
```

## 경계

- 서버·외부 API·키·유료 크레딧 0. 브라우저에서 결정적으로 실행된다.
- 실제 사용자 수·현장 검증 수를 꾸며내지 않는다 — 모든 수치는 가상 시나리오 실측 · 시간 모델이다.
- 이 페이지는 각 프로젝트로 나가는 링크만 두고 결제·신청·메시지 발송을 하지 않는다.

MIT License · 2026 송창기
