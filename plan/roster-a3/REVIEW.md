# 도감 202명 편입 검토

2026-12-31 KST · [출발점 199명](https://github.com/channyworks/haedong/commit/c622119c7addaa263ce6e1f00b7e2afdb6d28dc1) · [후보와 기사 대조표](../2026-12-30_1819_roster-a3.md)

원격 main과 지정 커밋이 같았다. 원본 JSON 3종과 후보 배열의 SHA-256을 기존 verify.py로 확인했다. 기존 199명의 내용과 상대 순서를 보존했다. 신규 세 인물의 15개 능력치는 모두 null이다. 신성·사택지적, 기존 가문, 저장점과 게임 배역은 변경하지 않았다.

| 항목 | 기준 | 편입 |
|---|---:|---:|
| 전체 / A / B / C / U | 199 / 45 / 2 / 2 / 150 | 202 / 48 / 2 / 2 / 150 |
| 고구려 / 백제 / 신라 | 22 / 29 / 36 | 23 / 30 / 37 |
| 출처 객체 / 확인된 고유 URL | 294 / 24 | 304 / 34 |

- 고정의 645년, 의직 647·648·660년, 김양도 660·662·668·669·670년이 검색된다. 의직 649년과 김양도 661·671년은 제외된다. 빈 연도는 이 도감의 기록 범위에 관한 정보다.
- 2026-12-31에 국사편찬위원회 DB에서 G1, B1~3, S1~6 본문을 대조했다. 금석문은 DB 판독문을 확인했다. 전체 원본 199명의 사료를 다시 판독한 범위는 아니다.
- 편입 단계에서는 647·662년 김유신, 669년 김흠순이 검색되지 않는 기존 상태를 재현한다. 두 사람의 기록은 별도 보강 패치에서 검토한다.

## 재현 절차

기준 커밋에서만 `python -X utf8 plan/roster-a3/verify.py .`를 실행한다. 202명에 대한 사전 검사 거부는 중복 적용 방지 동작이다. 패치에 생성 번들이 포함되어 있다. 적용 후 저장소 루트에서 검사한다.

```sh
python scripts/build_history.py --check
python scripts/check_preview.py
python -X utf8 -B -m unittest discover -s tests -v
node --test scripts/check_scenario.cjs scripts/check_strategy.cjs
node plan/roster-a3/check-roster.cjs .
git diff --check
```

검사 결과는 Python 4건, Node 시연 4건, 정적 파일 10종, DOM 대역에서 신규 84건과 기존 56건의 연도 검색, 동시 검색 3건, 신라 소속 검색 3건 통과다. 한자·이명과 신규 상세 창의 링크 10개도 확인했다. 별도 보존 패키지 31건 중 원본 문서·그림 등 전체 자산 없이 실행 가능한 23건만 통과했다.

실화면은 브라우저가 로컬 서버에 연결되지 않아 미검증이다. 로컬에서 `python -m http.server 8000 --bind 127.0.0.1`로 실행하고 [브라우저 검사](http://127.0.0.1:8000/plan/roster-a3/check-browser.html?base)에서 1280px·390px 결과를 확인한다. 이 검사는 실기기 검증을 대체하지 않는다. 검토 브랜치에서 Pages를 배포하지 않았다.
