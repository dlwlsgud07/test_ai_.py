import pytest
from load_scores import load_scores


# 테스트용 CSV 파일 생성
def make_csv(tmp_path, content):
    path = tmp_path / "scores.csv"
    path.write_text(content, encoding="utf-8")
    return path


# 정상 테스트 1: 정상적인 성적 데이터
def test_normal_scores(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,88\n윤보람,64\n")
    scores, errors = load_scores(path)

    assert scores == [("김하나", 88), ("윤보람", 64)]
    assert errors == []


# 정상 테스트 2: 학생 한 명
def test_single_student(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,90\n")
    scores, errors = load_scores(path)

    assert scores == [("김하나", 90)]
    assert errors == []


# 정상 테스트 3: 헤더만 있는 파일
def test_header_only(tmp_path):
    path = make_csv(tmp_path, "name,score\n")
    scores, errors = load_scores(path)

    assert scores == []
    assert errors == []


# 정상 테스트 4: 쉼표가 포함된 이름
def test_quoted_name(tmp_path):
    path = make_csv(tmp_path, 'name,score\n"최,네번",77\n')
    scores, errors = load_scores(path)

    assert scores == [("최,네번", 77)]
    assert errors == []


# 예외 테스트 1: 존재하지 않는 파일
def test_missing_file(tmp_path):
    path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        load_scores(path)


# 예외 테스트 2: 읽을 수 없는 경로
def test_unreadable_path(tmp_path):
    with pytest.raises(OSError):
        load_scores(tmp_path)


# 예외 테스트 3: 잘못된 헤더
# 명세에 예외 종류가 없어 ValueError로 가정한다.
def test_invalid_header(tmp_path):
    path = make_csv(tmp_path, "student,grade\n김하나,88\n")

    with pytest.raises(ValueError):
        load_scores(path)


# 예외 테스트 4: 완전히 비어 있는 파일
def test_empty_file(tmp_path):
    path = make_csv(tmp_path, "")

    with pytest.raises(ValueError):
        load_scores(path)


# 예외 테스트 5: 열 개수 부족
def test_missing_column(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나\n")
    scores, errors = load_scores(path)

    assert scores == []
    assert len(errors) == 1


# 예외 테스트 6: 열 개수 초과
def test_extra_column(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,88,90\n")
    scores, errors = load_scores(path)

    assert scores == []
    assert len(errors) == 1


# 예외 테스트 7: 이름 누락
def test_empty_name(tmp_path):
    path = make_csv(tmp_path, "name,score\n,88\n")
    scores, errors = load_scores(path)

    assert scores == []
    assert len(errors) == 1


# 예외 테스트 8: 점수 누락
def test_empty_score(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,\n")
    scores, errors = load_scores(path)

    assert scores == []
    assert len(errors) == 1


# 예외 테스트 9: 문자열 점수
def test_string_score(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,abc\n")
    scores, errors = load_scores(path)

    assert scores == []
    assert len(errors) == 1


# 예외 테스트 10: 실수 점수
def test_float_score(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,88.5\n")
    scores, errors = load_scores(path)

    assert scores == []
    assert len(errors) == 1


# 예외 테스트 11: 중복 이름
# 중복 처리 기준은 첫 번째 유효한 데이터 유지로 가정한다.
def test_duplicate_name(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,88\n김하나,95\n")
    scores, errors = load_scores(path)

    assert scores == [("김하나", 88)]
    assert len(errors) == 1


# 예외 테스트 12: 잘못된 행 이후 정상 데이터 처리
def test_continue_after_invalid_row(tmp_path):
    path = make_csv(
        tmp_path,
        "name,score\n김하나,abc\n윤보람,90\n"
    )
    scores, errors = load_scores(path)

    assert scores == [("윤보람", 90)]
    assert len(errors) == 1


# 경계값 테스트 1: 최솟값 0
def test_minimum_score(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,0\n")
    scores, errors = load_scores(path)

    assert scores == [("김하나", 0)]
    assert errors == []


# 경계값 테스트 2: 최댓값 100
def test_maximum_score(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,100\n")
    scores, errors = load_scores(path)

    assert scores == [("김하나", 100)]
    assert errors == []


# 경계값 테스트 3: 최솟값 미만 -1
def test_below_minimum(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,-1\n")
    scores, errors = load_scores(path)

    assert scores == []
    assert len(errors) == 1


# 경계값 테스트 4: 최댓값 초과 101
def test_above_maximum(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,101\n")
    scores, errors = load_scores(path)

    assert scores == []
    assert len(errors) == 1


# 종합 테스트: 정상 데이터와 잘못된 데이터 혼합
def test_mixed_data(tmp_path):
    path = make_csv(
        tmp_path,
        "name,score\n"
        "김하나,88\n"
        "이민수,101\n"
        "윤보람,64\n"
        "박지민,abc\n"
        "김하나,95\n"
        "서한별,100\n"
    )

    scores, errors = load_scores(path)

    assert scores == [
        ("김하나", 88),
        ("윤보람", 64),
        ("서한별", 100)
    ]

    assert len(errors) == 3


# 총 21개 테스트
# 정상 4개, 예외 12개, 경계값 4개, 종합 1개
#
# 명세에 따라 반환 형식은 (정상 결과, 오류 기록)으로 가정했다.
# 오류 기록의 세부 자료형이 명시되지 않아 기록 개수를 검사한다.
# 헤더 오류는 ValueError 발생을 가정했다.
# 중복 이름은 첫 번째 유효한 데이터를 유지한다고 가정했다.
# 실제 load_scores 함수에 대한 실행 검증은 하지 않았다.