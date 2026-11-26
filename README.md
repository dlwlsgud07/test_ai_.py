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
| 커버리지 | 측정 후 기입 | 78% |

## 5. 실패 원인

B 실험에서는 잘못된 헤더, 빈 파일, 중복 이름, 종합 데이터 검사에서 실패하였다. 명세서에 대한 AI의 해석과 실제 함수의 동작이 서로 달랐기 때문이다.

## 6. 실습 소감

실제 코드를 기반으로 작성한 테스트는 모두 통과했지만 명세서를 기반으로 작성한 테스트에서는 일부 실패가 발생하였다. 이를 통해 단순히 테스트 통과 여부만 확인하는 것이 아니라 명세와 실제 코드의 차이를 분석하는 것이 중요하다는 것을 알게 되었다.