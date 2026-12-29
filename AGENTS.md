# AGENTS — 타산지석 10호 (taesanji-10)

이 저장소에서 작업하는 에이전트(사람 포함)가 먼저 읽을 것.

- **원칙 문서**: 제품 원칙은 [`docs/PRODUCT.md`](docs/PRODUCT.md), 디자인 규칙은 [`DESIGN.md`](DESIGN.md), 위협 모델은 [`docs/SECURITY.md`](docs/SECURITY.md)에 있다. 셋을 어긋나게 바꾸지 않는다.
- **스스로 검증**: [`verify`](.claude/skills/verify/SKILL.md) 스킬과 [`.claude/skills/verify/verify.recipe.json`](.claude/skills/verify/verify.recipe.json) 레시피로 **실제로 실행**해 확인한 뒤에만 "끝났다"고 말한다. 건너뜀(skip)은 통과가 아니다.
- **숫자는 데이터에서만**: README·index.html·BENCHMARK_REPORT·EVIDENCE 의 수치는 `data/projects.json`의 값이어야 하고, `python3 scripts/verify_doc_sync.py --gate`가 "어긋남 0"이어야 한다.
- **그리기는 textContent로**: `app/app.js`는 DOM API만 쓴다(`innerHTML`·`eval` 0 — `tests/test_projects.py`가 검사).
- **경계**: 모든 수치는 가상 시나리오 실측 · 시간 모델이며 실사용자 수가 아니다. 실제 개인정보·비밀 키를 넣지 않는다. 외부 호출·결제·메시지 발송 금지.
- **자주 쓰는 명령**: `python3 -m unittest discover -s tests -p "test_*.py"` · `python3 scripts/verify_doc_sync.py --gate` · `python3 -m http.server 8810 --bind 127.0.0.1` · `LD_LIBRARY_PATH=/workspace/pwlibs python3 tests/e2e_ui.py --base http://127.0.0.1:8810`.
- **주간 유지보수**: [`docs/WEEKLY_MAINTENANCE.md`](docs/WEEKLY_MAINTENANCE.md).
