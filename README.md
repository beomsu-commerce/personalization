# beomsu-commerce personalization

이커머스 추천의 데이터 파이프라인, 모델 학습, 모델 서버, 실험 기록.

- 상점 앱은 [backend](https://github.com/beomsu-commerce/backend), 화면은 [web](https://github.com/beomsu-commerce/web) 저장소에 있음
- 추천 모델을 요청 경로에 넣었을 때 백엔드가 지켜야 할 것(지연, 신선도, 재고 제약, 과부하)을 측정함
- 질문과 성공 기준, 지금까지의 결론은 [personalization/README.md](personalization/README.md)에 있음

[![CI](https://github.com/beomsu-commerce/personalization/actions/workflows/ci.yml/badge.svg)](https://github.com/beomsu-commerce/personalization/actions/workflows/ci.yml)

## 폴더

| 경로 | 내용 |
|---|---|
| `personalization/pipeline/` | H&M, Amazon 데이터 수집과 정규화, 피처, ALS와 GenPage v1 학습([실행 순서](personalization/pipeline/README.md)) |
| `personalization/genpage2/` | GenPage v2 학습과 평가([설계와 결과](personalization/docs/genpage-v2/)) |
| `personalization/taobao/` | Taobao 데이터 실험 |
| `personalization/serving/` | GenPage 모델 서버(파이썬 HTTP) |
| `personalization/docs/` | 데이터 계약, 아키텍처, 실험 명세, 실행 기록(`runs/`) |
| `personalization/web/` | 이전 정적 화면. 지금 화면은 web 저장소 |
| `tools/` | 측정 스크립트와 문서 링크 검사 |

## 테스트

Python 3.12 기준. CI와 같은 명령.

```bash
python3.12 -m venv .venv-genpage && source .venv-genpage/bin/activate
pip install torch==2.14.0 --index-url https://download.pytorch.org/whl/cpu
pip install -r personalization/serving/requirements.txt -r personalization/requirements-genpage2.txt
hf download intfloat/multilingual-e5-small --include '*.json' --include '*.model' --include model.safetensors

cd personalization
python -m unittest discover -s genpage2/tests -t .
python -m unittest discover -s taobao/tests -t .
cd .. && python3 tools/check_doc_links.py
```

- H&M 데이터 없이 돎
- `hf download`는 임베딩 테스트가 읽는 모델을 미리 받는 단계

## 데이터

- H&M 데이터는 저장소에 없음. Kaggle 대회 규칙이 재배포를 금지함
- 각자 대회 규칙을 확인하고 동의한 뒤 받음. `python3 personalization/pipeline/fetch_hm.py`는 Kaggle 인증이 필요 없는 Hugging Face의 제3자 미러에서 받음. `personalization/data/hm/raw/`에 parquet으로 저장됨([필드 설명](personalization/docs/00-data.md))
- 고객 id가 든 실험 산출물도 커밋하지 않음. 다시 만드는 방법은 [runs/README.md](personalization/docs/runs/README.md)에 있음

## 측정 스크립트의 전제

상점 앱을 띄우는 `tools/run-*.sh` 는 [backend](https://github.com/beomsu-commerce/backend) 의 jar 와 도구를 씀. 두 저장소를 나란히 clone 하고 위치를 `BACKEND_DIR` 로 넘김

```bash
git clone https://github.com/beomsu-commerce/backend.git
git clone https://github.com/beomsu-commerce/personalization.git
(cd backend && ./gradlew -p commerce bootJar && docker compose -p pay up -d mysql redis)
cd personalization
BACKEND_DIR=../backend PY=/path/to/genpage-venv/bin/python bash tools/run-overload-real-model.sh
```

- 변수가 없거나 필요한 파일이 없으면 앱과 모델 서버를 띄우기 전에 멈추고 무엇이 없는지 알림
- backend 스크립트를 직접 돌리면 결과가 이 저장소의 `personalization/docs/runs/` 에 남음. 이때는 `PERSONALIZATION_DIR` 를 넘김. 결과 위치(`OUT` 또는 `OUT_DIR`)를 직접 주면 필요 없음
- 옛 측정을 잰 때의 코드로 돌리는 방법은 [runs/README.md](personalization/docs/runs/README.md#측정-기록의-커밋) 에 있음

## 기록 읽는 법

- 문서의 `#번호` 이슈와 PR은 대부분 저장소를 나누기 전의 [backend 이슈](https://github.com/beomsu-commerce/backend/issues?q=is%3Aissue) 번호
- 설계 결정은 [backend의 ADR](https://github.com/beomsu-commerce/backend/tree/main/docs/adr)에 있음
