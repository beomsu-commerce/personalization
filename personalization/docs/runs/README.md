# 저장소에서 뺀 자료

H&M 고객 id 가 들어 있던 실험 원자료 100개 파일을 2026-12-30 에 이력까지 지웠다.

- 이유: H&M 데이터는 Kaggle 대회 규칙이 재배포를 금지한다. 원자료에는 고객 77,236명의 id 와 고객마다의 추천 상품이 함께 있었다
  - 근거: [대회 규칙 7절](https://www.kaggle.com/competitions/h-and-m-personalized-fashion-recommendations/rules)
- 남긴 것: 리포트, 합친 결과(`*-eval.json`, `merged-*.json`), 짝 비교(`paired-*.json`), 실행 로그. 리포트의 수치는 모두 여기에 있다
- 고객 id 를 다른 값으로 바꿔 남기는 방법은 쓰지 않았다. 고객마다의 상품 목록이 그대로 남기 때문이다

| 실험 | 뺀 파일 | 개수 | 다시 만드는 스크립트 |
|---|---|---:|---|
| `20260927-v2-c5-mall` | `m?-eval-*.json.gz` | 20 | `tools/run-c5.sh` |
| `20260927-v2-wbc2-run3` | `wbc2-w1-eval-*.json.gz`, `wbc2-w1-eval-*.log.gz` | 10 | `tools/run-wbc2.sh` |
| `20260928-v2-d2-ranker` | `g1-eval-*.json.gz`, `g1-eval-*.log.gz` | 10 | `tools/run-d2.sh` |
| `20260929-v2-d2-holdout` | `g1-final-*.json.gz`, `g1-final-*.log.gz`, `r-final/pages.json.gz` | 11 | `tools/run-d2-holdout.sh` |
| `20260929-v2-d3-page` | `final/B-*.json.gz`, `final/G-row-*.json.gz`, `validate/B-*.json.gz`, `validate/G-full-*.json.gz`, `validate/G-row-*.json.gz` | 14 | `tools/run-d3.sh` |
| `20260930-v2-d4-hybrid-rows` | `final/H-4-*.json.gz`, `validate/H-0.5-*.json.gz`, `validate/H-1-*.json.gz`, `validate/H-2-*.json.gz`, `validate/H-4-*.json.gz`, `validate/H-8-*.json.gz` | 18 | `tools/run-d4.sh` |
| `20261001-v2-d5-thin-rows` | `final/H-thin-4-*.json.gz`, `validate/G-row-thin-*.json.gz`, `validate/H-thin-4-*.json.gz` | 12 | `tools/run-d5.sh` |
| `20261004-s2-app` | `accounts.json`, `m1.json`, `sample.json` | 3 | `tools/run-s2.sh` |
| `20261004-v2-t3-row-side` | `validate/T3-*.json.gz` | 2 | `tools/run-t3.sh` |

## 다시 만드는 방법

1. Kaggle 에서 규칙에 동의한 뒤 `python3 personalization/pipeline/fetch_hm.py`(Hugging Face 의 제3자 미러에서 받는다)로 받고 `normalize_hm.py` 로 정규화한다. 원본은 `personalization/data/hm/raw/` 에 놓인다. 필드는 [데이터 문서](../00-data.md)에 있다
2. 각 리포트의 「재현」 명령을 돌린다. 모델 체크포인트와 순위 점수가 먼저 있어야 한다
3. 조각 JSON 을 `gzip` 으로 줄이면 뺀 파일과 같은 이름이 된다
4. `tools/run-s1.sh` · `run-s3.sh` · `run-s4.sh` 는 D3 의 `B-1.json.gz` 와 D5 의 `H-thin-4-*.json.gz` 를 `$GENPAGE_DATA/hm/runs-archive/<실험>/final/` 에서 읽는다. 다른 곳에 두면 `B_PAGES` · `H_PAGES` 로 준다

- 고객 표본과 부트스트랩은 시드를 고정했지만 학습까지 다시 하면 소수점 끝자리는 달라질 수 있다
- `paired-*.json` 과 로그에 적힌 조각 경로는 측정 당시의 기록이라 고치지 않았다
- 고객별 결과는 앞으로도 커밋하지 않는다. `.gitignore` 가 위 이름들을 막는다

## 측정 기록의 커밋

저장소를 나누기 전의 측정은 앱, 스크립트, 결과가 한 저장소에 있던 상태에서 쟀다. 그 이력은 [backend](https://github.com/beomsu-commerce/backend) 에 남아 있다.

- 나누기 직전 상태는 backend 의 [`monorepo-final` 태그](https://github.com/beomsu-commerce/backend/tree/monorepo-final). 이 저장소에는 태그가 없다
- 아래 표의 커밋은 모두 backend 저장소의 것이다. 이 저장소의 이력에는 없다
- 표의 커밋은 **결과를 추가한 커밋**이다(그 경로의 파일이 처음 더해진 커밋). 잰 때의 코드와 다를 수 있다
- 리포트가 스스로 적은 커밋 두 개(`7b9a08a`, `e4a4627`)는 두 저장소 어느 쪽에도 없다. 이력을 다시 쓰며 해시가 바뀐 것으로 보인다
- 옛 코드로 돌릴 때는 backend 에서 `git worktree add ../backend-old <커밋>` 으로 작업 트리를 만든다. 당시 폴더 구조는 지금과 다를 수 있다

| 기록 | 결과를 추가한 커밋 | 리포트가 적은 커밋 |
|---|---|---|
| `20260921-e1-신선도-지연` | `7f7b8379` | `7b9a08a`(두 저장소에 없음) |
| `20260921-e2-online-offline-일치율` | `cd2473a5` |  |
| `20260921-e2b-원자화-재측정` | `2d0040b8` |  |
| `20260921-e2c-순서관대-재측정` | `78e2fc17` |  |
| `20260921-e2e-m2-잔여-재측정` | `289c002d` |  |
| `20260921-e2f-창집계-재측정` | `0b736173` |  |
| `20260921-e3-과부하-degradation` | `3de72a7c` |  |
| `20260921-e4-제약-재검증` | `78bdacbb` |  |
| `20260921-e4b-제약-재검증-실재고` | `860ece68` |  |
| `20260921-e4c-풀크기별-확인비용` | `b86b091b` |  |
| `20260921-e4c-풀크기와-창` | `b86b091b` |  |
| `20260921-e4c-모델지연-축` | `b86b091b` |  |
| `20260921-e4c-창만-분리` | `b86b091b` |  |
| `20260921-e5-생성-범위-예산` | `d881406b` |  |
| `20260921-e6-캐시-압축-임계값` | `b07d2725` |  |
| `20260921-m7-홈-조립` | `7014c5d7` |  |
| `20260921-m7c-되채우기-반복` | `2d953d4b` |  |
| `20260921-m7c-인기신호-실제` | `2d953d4b` |  |
| `20260921-m7c-인기신호와-되채우기` | `2d953d4b` |  |
| `20260921-m7c-되채우기-깊이2` | `2d953d4b` |  |
| `20260921-m7c-인기신호-stride` | `2d953d4b` |  |
| `20260923-e1b-cdc-대-아웃박스` | `ce060725` |  |
| `20260924-014817-e4b-생성중차단` | `516353f3` |  |
| `20260924-020016-e4b-생성중차단-실카탈로그` | `516353f3` |  |
| `20260924-020918-e4b-생성중차단-실카탈로그-재현` | `516353f3` |  |
| `20260924-ab-e2e` | `c2814516` |  |
| `20260924-cache-concurrency` | `0cd65fc6` |  |
| `20260924-genpage-next-page` | `2c98e1e6` |  |
| `20260924-genpage-purchases` | `e71f4141` |  |
| `20260924-overload-real-model` | `a28d16b2` |  |
| `20260924-overload-sensitivity` | `01659518` |  |
| `20260925-page2-capacity` | `fe21cbf9` |  |
| `20260925-v2-overload` | `bf10ff81` |  |
| `20260925-v2-x1-context` | `69923c05` |  |
| `20260925-v2-x3-stock-race` | `a674b83b` |  |
| `20260925-v2-x3-stock-race-2` | `a674b83b` |  |
| `20260925-v2-x4-budget` | `d5237dd1` |  |
| `20260926-admission-window` | `55f67b7d` |  |
| `20260926-codec-implementation` | `86b00f3a` |  |
| `20260926-page2-model-container` | `a9398e9d` |  |
| `20260926-refill-depth` | `3fdc24be` |  |
| `20260926-v2-virtual-ab` | `d2143ee4` |  |
| `20260926-v2-wbc2` | `3afb0db5` |  |
| `20260926-v2-x5-replay` | `473c9115` |  |
| `20260926-v2-x6-page-overload` | `e8d1575f` |  |
| `20260927-v2-c5-mall` | `60c12c27` |  |
| `20260927-v2-wbc2` | `68d54197` |  |
| `20260927-v2-wbc2-run3` | `5b5cc314` |  |
| `20260928-v2-d2-ranker` | `5f0cad9e` |  |
| `20260929-v2-d2-holdout` | `ea7cc2dd` |  |
| `20260929-v2-d3-page` | `452c4eaf` |  |
| `20260930-t1-taobao` | `d1af1508` |  |
| `20260930-t2-taobao-features` | `8a441e52` |  |
| `20260930-v2-d4-hybrid-rows` | `2b28fec5` |  |
| `20261001-v2-d5-thin-rows` | `62a0e3b1` |  |
| `20261004-s1-serving` | `8d52d73c` |  |
| `20261004-s2-app` | `7a0aab30` |  |
| `20261004-s3-paired-ab` | `4bf2155a` |  |
| `20261004-v2-t3-row-side` | `30e5a7fe` |  |
| `20261005-c2-usl` | `d17516ff` |  |
| `20261005-s4-app-config-ab` | `7c6b520b` | `e4a4627`(두 저장소에 없음) |
| `amazon-quality-report.md` | `c8bee3e3` |  |
| `hm-als-report.md` | `289e254a` |  |
| `hm-baseline-report.md` | `3848cc28` |  |
| `hm-catalog-promotion.md` | `e3f2dd73` |  |
| `hm-genpage-report.md` | `4f6b57fb` |  |
| `hm-images.md` | `e3f2dd73` |  |
| `hm-quality-report.md` | `c8bee3e3` |  |
