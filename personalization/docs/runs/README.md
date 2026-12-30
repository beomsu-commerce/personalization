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
