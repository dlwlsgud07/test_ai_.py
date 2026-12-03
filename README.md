# 11주차 AI 협업 프로그래밍

- 학번: 2026100525
- 이름: 이진형

## 1. 실습 목적

pytest를 활용하여 단위 테스트를 작성하고, AI에게 실제 코드를 제공한 경우와 명세서를 제공한 경우의 테스트 결과를 비교한다.

## 2. 파일 구성

- `load_scores.py`: 성적 CSV 파일 처리 함수
- `test_load_scores.py`: 직접 작성한 단위 테스트
- `test_ai_A.py`: 실제 코드 기반 AI 단위 테스트
- `test_ai_B.py`: 명세서 기반 AI 단위 테스트
- `scores.csv`: 성적 데이터
- `empty.csv`: 헤더만 있는 CSV 파일
- `weird.csv`: 비정상 데이터가 포함된 CSV 파일

## 3. 실행 방법

pytest 및 커버리지 설치

```bash
py -m pip install pytest pytest-cov
```

A 실험 실행

```bash
py -m pytest test_ai_A.py -v
```

B 실험 실행

```bash
py -m pytest test_ai_B.py -v
```

커버리지 측정

```bash
py -m pytest test_ai_A.py --cov=load_scores --cov-report=term-missing
py -m pytest test_ai_B.py --cov=load_scores --cov-report=term-missing
```

## 4. 실험 결과

| 항목 | A 실험 | B 실험 |
|---|---:|---:|
| 전체 테스트 | 16 | 21 |
| 통과 | 16 | 17 |
| 실패 | 0 | 4 |
| 통과율 | 100% | 80.95% |
| 커버리지 | 80% | 78% |

## 5. 실패 원인

B 실험에서는 잘못된 헤더, 빈 파일, 중복 이름, 종합 데이터 검사에서 실패하였다. 명세서에 대한 AI의 해석과 실제 함수의 동작이 서로 달랐기 때문이다.

---

# 12주차 AI 협업 프로그래밍

## 1. 실습 목적

Pandas를 활용하여 성적 데이터를 정제하고 분석하며, 손계산과 pytest를 통해 결과의 정확성을 검증한다.

## 2. 파일 구성

- `week12/analysis.py`: 데이터 정제 및 분석 코드
- `week12/test_analysis.py`: 자동 검증 테스트 코드
- `week12/scores_2026.csv`: 성적 데이터
- `week12/scores_2026_cp949.csv`: 인코딩 확인용 데이터
- `week12/mini.csv`: 손계산 검증용 데이터
- `week12/prompts.txt`: AI 실습 프롬프트

## 3. 데이터 정제 결과

| 단계 | 행 수 |
|---|---:|
| 원본 데이터 | 114 |
| 빈칸 제거 | 108 |
| 중복 제거 | 104 |
| 공백 제거 | 104 |
| 범위 밖 점수 제거 | 100 |

## 4. 분석 결과

| 구분 | 1반 | 2반 |
|---|---:|---:|
| 전체 평균 | 78.24 | 71.44 |
| 수학 | 60.00 | 64.00 |
| 영어 | 76.00 | 79.00 |
| 프로그래밍 | 84.00 | 88.00 |

## 5. 검증 결과

- 전체 점수 합계: 7484점
- 정제 후 데이터: 100행
- 1반 수학 평균: 60점
- mini.csv 정제 후: 7행
- mini.csv 1반 평균: 80점
- mini.csv 2반 평균: 70점
- 손계산과 코드 실행 결과 일치

## 6. pytest 실험 결과

| 실험 | 결과 |
|---|---|
| 정상 코드 | 4 passed |
| 공백 제거 기능 중단 | 1 failed, 3 passed |
| 점수 허용 범위 변경 | 1 failed, 3 passed |
| 정상 코드 복구 | 4 passed |

## 7. 실행 방법

저장소 최상위 폴더에서 실행한다.

```bash
cd week12
python -m pip install pandas pytest
python analysis.py
python -m pytest test_analysis.py -q
```

## 8. 실습 결론

전체 평균은 1반이 높았지만 과목별 평균은 모두 2반이 높았다. 이러한 결과는 반별 과목 데이터의 비중 차이로 발생한다. 이번 실습을 통해 단순히 평균만 비교하는 것이 아니라 데이터의 구성과 분석 조건도 함께 고려해야 한다는 것을 알게 되었다.

## 6. 실습 소감

실제 코드를 기반으로 작성한 테스트는 모두 통과했지만 명세서를 기반으로 작성한 테스트에서는 일부 실패가 발생하였다. 이를 통해 단순히 테스트 통과 여부만 확인하는 것이 아니라 명세와 실제 코드의 차이를 분석하는 것이 중요하다는 것을 알게 되었다.
