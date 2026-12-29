# DESIGN — 타산지석 10호 (통합 허브)

## 색 (color / palette)

- 종이: `--paper #fbf7ef`, `--paper-2 #f2ead9`, 카드 `--card #fffdf8` — 10개 프로젝트와 같은 따뜻한 종이 톤.
- 먹: `--ink #1c2622`, 보조 `--ink-soft #44514b`.
- 소나무(주): `--pine #1f3a32`, `--pine-2 #2c5347` — 제목·단추·칩 선택.
- 감(강조): `--persimmon #b4532a`, `--persimmon-ink #87391a` — 번호·링크·실측 근거 줄.
- 테두리 `--line #d6cab4`, 초점 `--focus #0b4f9c`.
- 대비: 본문·보조글·배지·단추 모두 WCAG AA 4.5:1 이상(실측 최저는 `docs/ui-craft-local.json`의 contrast_rows).

## 글꼴 (typography)

- 제목: `--serif` (Noto Serif KR · Noto Serif CJK KR · Nanum Myeongjo · Batang) — 표지 느낌.
- 본문·단추: `--sans` (Apple SD Gothic Neo · Malgun Gothic · Noto Sans KR) — 시스템 글꼴만, 외부 글꼴 호출 0.
- 크기: 본문 18px, h1 clamp(1.75rem, 5vw, 3rem), 카드 제목 1.22rem, 훅 1rem, 수치 1.02rem, 근거 0.86rem.
- 숫자는 `font-variant-numeric` 대신 라벨/값 좌우 정렬(`.stat` flex)로 읽기 쉽게 둔다.

## 간격 (spacing / layout)

- 최대 폭 1120px, 쪽 여백 20px(520px 이하 16px). 섹션 위 여백 42px.
- 카드 격자: 1열(모바일) → `repeat(auto-fill, minmax(300px, 1fr))` (≈680px부터 2열, 넓으면 3열).
- 카드는 flex 열, 단추 줄은 `margin-top: auto`로 바닥 정렬. 반지름 14px, 테두리 2px `--line`.
- `html, body { overflow-x: clip }` — 390px에서 넘침 0.

## 컴포넌트 (components)

- `.filter-chip`(최소 높이 44px, `aria-pressed`) — 갈래 거르기: 전체·기록·기록관리·소상공인·복지·학교·행정.
- `.card` — 번호(`.card-num`)·갈래(`.card-group`)·제목(`.card-title` + `.card-sub`)·대상(`.card-person`)·훅(`.card-hook`)·수치(`.card-stats`/`.stat`)·근거(`.card-basis`)·단추(`.btn-primary`·`.btn-ghost`).
- `.basis-banner` — "가상 시나리오 실측 · 시간 모델" 고지.
- `.eyebrow` 배지, `.summary-row` 요약 4칸, `.guide-list` 읽는 법, `.spec-list` 공통 규격.

## 접근성 (accessibility)

- `lang="ko"`, 단일 h1, 건너뛰기 링크(`.skip-link`), `:focus-visible` 3px 외곽선.
- 44px 이상 터치 대상, `touch-action: manipulation`, `prefers-reduced-motion`에서 움직임 끔.
- 대비 4.5:1 이상, 색만으로 뜻을 전하지 않음(칩 선택은 `aria-pressed` + 색 반전).
- 390px·375px·320px 가로 넘침 0.
- 자바스크립트가 꺼져 있으면 `<noscript>` 안내와 `data/projects.json` 경로를 보여 준다.
