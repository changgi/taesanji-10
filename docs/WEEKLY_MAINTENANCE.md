# 주간 유지보수 — 타산지석 10호 (taesanji-10)

매주 월요일 10분. 체크박스를 하나씩 확인하고, 바꾼 것은 커밋 메시지에 적는다.

## 죽은 코드 (dead code)

- [ ] `app/app.js`에 쓰이지 않는 함수·선택자가 없는지 확인한다.
- [ ] `data/projects.json`의 `groups` 중 카드가 하나도 없는 갈래가 없는지 `tests/test_projects.py`로 확인한다.
- [ ] `docs/screenshots/`의 옛 사진이 남아 있지 않은지 확인한다.

## 불안정 테스트 (flaky)

- [ ] `python3 -m unittest discover -s tests -p "test_*.py"`를 세 번 연속 돌려 결과가 같은지 본다.
- [ ] `python3 scripts/verify_doc_sync.py --gate`가 "어긋남 0"인지 확인한다.
- [ ] Chromium 이 있는 환경에서 `tests/e2e_ui.py`와 `tests/ui_audit.py`를 돌려 통과하는지 확인한다(없으면 화면 시험은 건너뛴 것이지 통과가 아니다).

## CI (파이프라인)

- [ ] `.github/workflows/ci.yml`이 초록인지 확인한다(gitleaks·단위 시험·문서 대조·화면 200).
- [ ] CI 실행 시간이 10분 안인지 본다(`timeout-minutes: 10`).
- [ ] Pages build and deployment 가 success인지 확인한다.

## 번들·용량 (bundle)

- [ ] `index.html`·`app/*`·`data/projects.json` 합이 100KB 안인지 확인한다(`du -b`).
- [ ] 외부 글꼴·스크립트·라이브러리 요청이 0건인지 브라우저 네트워크 탭에서 본다.
- [ ] 카드 링크 10개가 모두 HTTP 200인지 확인한다(`curl -s -o /dev/null -w "%{http_code}"`).

## 문서 (doc)

- [ ] README의 제목·전→후 수치가 `data/projects.json`과 같은지 확인한다(`verify_doc_sync.py`).
- [ ] `DESIGN.md`의 대비·글씨 크기 값이 `docs/ui-audit-local.json`의 실측과 같은지 본다.
- [ ] "가상 시나리오 실측 · 시간 모델, 실사용자 수 아님" 문구가 README·화면·BENCHMARK_REPORT에 남아 있는지 확인한다.

## 의존성·보안 (dependency / secret)

- [ ] 런타임 의존성이 0인지 확인한다(`package.json` 없음, Python 표준 라이브러리만).
- [ ] gitleaks가 초록인지 확인하고, `docs/nextsast.json`이 최신 스캔인지 확인한다.
- [ ] 10개 프로젝트 라이브 URL과 저장소가 그대로인지 확인하고, 바뀌었으면 `data/projects.json`을 고친다.
