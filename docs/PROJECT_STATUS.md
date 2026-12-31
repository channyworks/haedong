# 프로젝트 현황

마지막 갱신 2026-12-31 · PoC · 도감 U등급 선행 검토 5명 반영

## 통합 기획과 도감

- 기존 5국 군령·저장·소설 시연에 통합 인물 도감, 국가 특성·정치·가문, 외교·전선, 변경 세력, 성장·노화, 연표와 발해를 추가했다. 시나리오 27건과 세력 23건이 있으며 6개 국가 정치도와 14개 가문이 포함된다. 연표에서 실행 가능한 캠페인은 기존 645년 시연이다. [통합 기획](design/WORLD_DESIGN.md)
- 도감 202건의 등급은 A 53, B 2, C 2, U 145이다. 이전 목록 전체는 미확보 상태이며 신규 조사 항목 15건과 첨부 표 기반 게임 능력치 91건을 추적한다. [원본 회수 기록](history/ROSTER_AUDIT.md) · [검증 보고서](history/SOURCES.md)
- [U등급 선행 검토](history/weekly/2026-12-31.md)에서 윤충·의자왕·김춘추·선덕여왕·영류왕을 A로 상향하고 영류왕의 618년 기록을 추가했다. 현행 검사 `node plan/roster-a3/check-roster.cjs . --current`와 번들·공개 파일 검사, Python 4건, Node 4건을 통과했다. 다음 정기 검토는 나머지 145명 중 5명이 대상이다.
- 전략 AI가 다섯 국가와 여섯 변경 세력의 턴별 판단을 계산한다. 수동·관전·결과 진행은 같은 645년 군령 판정을 사용한다. 실제 정식 전역 엔진과의 연결은 설계 단계다. [정치·AI 설계](design/POLITICAL_SYSTEMS.md)
- 2026-12-31 [3인 편입 검토](../plan/roster-a3/REVIEW.md)에서 기존 199건 보존과 추가 3건, 번들, 연도 검색 140건을 확인했다. `c622119`의 검증기로 재생성한 JSON은 [3인 편입 커밋](https://github.com/channyworks/haedong/commit/8798af48d3b77042581b3a3448747c090beda578)의 정본과 바이트 단위로 일치했다.
- [활동 연도 보강](../plan/roster-a3/YEARS.md)을 [별도 커밋](https://github.com/channyworks/haedong/commit/b7be2867f5cc2c079f082da3e1c443426d662ce8)에 반영했다. 김유신과 김흠순 두 항목만 바뀌었고 인원과 등급 분포는 그대로다. 출처 308건 중 확인 64건이며 확인 URL은 중복을 제외해 35개다.
- 2026-12-31 [Pages 패키징과 배포](https://github.com/channyworks/haedong/actions/runs/52857316939)가 성공했다. [공개 도감](https://channyworks.github.io/haedong/scenario-preview/#people)에서 전체 202건, 645년 39건(고정의 포함), 647년 18건(의직·김유신), 662년 17건(김양도·김유신), 669년 13건(김양도·김흠순)을 확인했다. 신라 소속으로 좁히면 647·662·669년에 각 5건이며 김유신(647·662)과 김흠순(669)이 검색된다.
- 이전 보강본(`b7be286`) 검사는 저장소 루트에서 `python scripts/build_history.py --check`와 `node plan/roster-a3/check-roster.cjs . --supplement`로 실행한다. 202명 기준으로 연도 140건과 동시 검색·소속 각 3건, Python 데이터 4건, Node 시연 4건을 통과했다. `verify.py`는 199명 기준본 전용이다.
- 2026-11-22 당시 Python 데이터 검사 4개, 기존 보존 패키지 검사 31개, Node 시연 회귀 4개가 통과했다. 로컬 Chrome 1280px·390px와 직접 파일 실행에서 도감 검색·필터·모달, 정치도와 연표, AI, 기존 지도와 플레이 진입을 확인했다. Windows 체크아웃 설정을 보존 패키지의 LF 바이트 기준에 맞췄다.
- 이전 배포에서 Pages가 `2fc4e8a`를 배포했다. 같은 화면 크기로 공개 URL의 도감·도식·연표·전략 AI와 기존 지도·플레이 진입을 재검증했다. 검사한 앱에서 자바스크립트 예외와 정적 파일 로드 오류가 없었다. [Actions 배포 실행](https://github.com/channyworks/haedong/actions/runs/45028061504) · [공개 PoC](https://channyworks.github.io/haedong/scenario-preview/)
- 공개 아티팩트는 기존 루트와 `/haedong/scenario-preview/`에 각각 동일한 HTML·CSS·JS 10종을 제공한다. 이번 배포의 정적 파일과 변경분에서 자격 증명, 개인 이메일, 로컬 사용자 경로 패턴이 발견되지 않았다. 원고·이미지·제작 캡처·압축본은 Pages 아티팩트에 포함되지 않는다. [배포 가이드](DEPLOYMENT_GUIDE.md)

## 5국 플레이와 소설 시연

- 645년 5국 선택, 입문용 고구려 안시성, 네 턴의 군령과 세력별 목표를 구현했다. 브라우저에서 판을 복원하고 역사 배경과 플레이 이력 기반 소설 초안을 편집·저장할 수 있다. [5국 플레이와 소설 설계](PLAY_TO_NOVEL.md)
- 현재 등록은 거점 35곳, 기록·전승 인물 112명, 창작 인물 1명이다. 고구려 17 / 백제 23 / 신라 23 / 왜 25 / 당 24명이 국가별 100인 목표의 현재치다.
- 정사·금석문·야사·전승·창작 출처와 기록 시기를 표시한다. 지도는 공개 해안선과 출처를 단 거점 위치를 사용한다.
- 지도·열전 데이터와 5국 판정 검사는 `node --test scripts/check_scenario.cjs`로 실행한다. 로컬 Chrome 1280px와 390px 에뮬레이션에서 각 세력 완료, 이력 복원과 초안 다운로드를 확인했다.
- 배포 커밋 `66e1f7e398816697c9d40c70d7b6becb4b53da2b`의 [Pages 실행](https://github.com/channyworks/haedong/actions/runs/45023640764)이 성공했다. [공개 URL](https://channyworks.github.io/haedong/)에서 같은 두 화면 크기로 거점·출처 조회, 5국 플레이, 이력 복원, 소설 편집과 다운로드를 재검증했다.

## 최초 Pages 공개와 기존 검증

- 작업 시작 기준은 `cdb07a5`다. `d884561`의 안시성 웹 기획안과 `cdb07a5`의 루트 테스트 페이지 구조를 보존했다. 배포 준비 커밋은 `main`에서 제목 `feat: establish HAEDONG PoC deployment and agent documentation`으로 찾을 수 있다.
- 기획안에 5국과 거점 14개, 대표 인물 16명이 있다. `deploy-pages.yml`이 허용된 네 파일을 패키징하며 이전 워크플로는 새 파일로 통합했다.
- 기존 테스트 31개는 Windows Python UTF-8 모드에서 모두 통과했다. JavaScript 구문, 워크플로 YAML 구문, 파일 목록과 Pages 접두 경로를 확인했다.
- 로컬 Chrome 1280px와 iPhone 13 390px 에뮬레이션에서 `/haedong/`와 직접 파일 실행, 지도, 거점·열전 이동, 뒤로 가기, 이명 검색과 브리핑을 확인했다. 테스트 중 브라우저 스크립트 오류나 필수 리소스 HTTP 오류가 없었다. 실제 모바일 기기 검증은 남아 있다.
- 배포 커밋 `cc156a62808850f957b4abda4adfbf7b043e9ed8`의 [Actions 실행](https://github.com/channyworks/haedong/actions/runs/45021775821)이 성공했다. [공개 사이트](https://channyworks.github.io/haedong/)에서 시나리오 HTML과 CSS·JS 세 파일의 HTTP 200을 확인했다.

## 공개 상태와 검토 사항

- 원격 저장소가 Public으로 전환된 상태에서 배포가 실행됐다. 이번 작업에서는 저장소 공개 범위를 변경하지 않았다.
- 현재 파일과 접근 가능한 이력의 136개 기존 경로·객체 조합을 검토했다. 텍스트, ZIP·Word 내부의 텍스트, PDF 추출 텍스트·메타데이터, 이미지 EXIF 문자열에서 지정한 자격 증명 및 내부망 URL 패턴이 발견되지 않았다. 패턴 검사는 민감정보 부재를 보증하지 않는다.
- Git 커밋 메타데이터에서 작성자·커미터 이메일 유형을 확인했다. `09_References/production_brief.jpg`는 내부 제작 대화 캡처다. 해당 이미지, `09_References/haedong_v01.zip`, v1.0 원고·제작 자료의 저장소 공개 적합성은 권리자 확인이 필요하다.

## 다음 우선순위

자료·이력 공개 적합성 확인 → 실제 모바일 기기 검증 → 5국 인물과 출처 보강 → 세력 간 상호작용과 사건 원장 검토. MVP 기술 스택과 요금제는 [로드맵](ROADMAP.md)에 따라 추후 결정한다.
