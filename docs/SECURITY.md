# SECURITY — 타산지석 10호 (taesanji-10 위협 모델)

## 자산 (asset / 보호 대상)

- 허브 페이지의 정확성: 10개 프로젝트의 제목·실측 수치·라이브 링크가 실제와 같은 것(숫자를 꾸며내지 않는 것).
- 방문자의 브라우저: 이 페이지는 외부 스크립트·분석 도구·쿠키를 쓰지 않는다.
- 저장소 자체(공개돼도 비밀·실제 개인정보가 없어야 함).

## 행위자 (actor / 위협 주체)

- `data/projects.json`이나 링크를 바꿔 다른 곳으로 보내려는 변조.
- 카드 내용을 HTML로 끼워 넣어 스크립트를 실행하려는 악의적 텍스트.
- 저장소·CI에 비밀 키를 커밋하려는 실수(자동화 계정·토큰).

## 신뢰 경계 (trust boundary)

- 브라우저 안(정적 HTML/CSS/JS + `data/projects.json`)이 유일한 실행 경계다. 서버·외부 API·분석 도구·쿠키 호출이 없다.
- 카드의 모든 문자열은 `textContent`로만 DOM에 넣는다(`innerHTML`·`outerHTML`·`document.write`·`eval` 사용 0 — `tests/test_projects.py`가 검사).
- 바깥으로 나가는 것은 카드의 `<a href>` 링크(10개 라이브·저장소)뿐이고, 클릭 전에는 요청하지 않는다.
- `fetch`는 같은 출처의 상대 경로(`data/projects.json`)만 부른다.

## 위협 (STRIDE)

- **Spoofing**: 없음 — 로그인·계정이 없다.
- **Tampering**: 데이터 문자열을 HTML로 해석하지 않는다(`textContent`). 링크 주소는 `data/projects.json`의 고정 https URL이다.
- **Repudiation**: 사용 기록을 서버에 남기지 않는다(설계상 저장 없음).
- **Information disclosure**: 입력 칸·쿠키·추적이 없다. 저장소에는 공개된 프로젝트 정보만 있다.
- **Denial of service**: 카드 10개를 그리는 DOM 연산이 전부다. 데이터 파일은 10KB 안팎이다.
- **Elevation of privilege**: 없음 — 권한·계정 개념이 없다.

## 비밀 (secret / 키 관리)

- API 키·토큰·비밀번호·인증서를 전혀 쓰지 않는다(외부 호출 0). CI는 `GITHUB_TOKEN`만 gitleaks에 넘기고, gitleaks가 저장소 이력을 스캔한다.
- 실제 개인정보(실제 연락처·계좌·주민번호) 0건 — 프로젝트 수치는 모두 가상 시나리오에서 나온 요약값이다.

## 신고 (report)

- 보안 문제를 찾으면 GitHub 저장소 `changgi/taesanji-10`의 Issues에 제목 「[security]」로 알려 주세요. 공개가 곤란한 내용은 저장소 소유자(송창기)에게 GitHub을 통해 비공개로 전달해 주세요.
- 이 저장소는 정적 데모이며 실제 개인정보를 받지 않는다. 실제 개인정보를 이슈에 적지 마세요.
