
import pytest
from load_scores import load_scores


def make_csv(tmp_path, content):
    path = tmp_path / "scores.csv"
    path.write_text(content, encoding="utf-8-sig")
    return path


# ==========================
# 정상 테스트
# ==========================

# 1. 정상적인 성적 데이터
def test_normal_scores(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,88\n윤보람,64\n")
    assert load_scores(path) == (
        [("김하나", 88), ("윤보람", 64)], []
    )


# 2. 빈 줄 건너뛰기
def test_blank_line(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,88\n\n윤보람,64\n")
    assert load_scores(path) == (
        [("김하나", 88), ("윤보람", 64)], []
    )


# 3. 쉼표가 포함된 이름
def test_quoted_name(tmp_path):
    path = make_csv(tmp_path, 'name,score\n"최,네번",77\n')
    assert load_scores(path) == ([("최,네번", 77)], [])


# 4. 중복 이름 모두 유지
def test_duplicate_names(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,88\n김하나,95\n")
    assert load_scores(path) == (
        [("김하나", 88), ("김하나", 95)], []
    )


# 5. 이름과 점수의 공백 제거
def test_whitespace(tmp_path):
    path = make_csv(tmp_path, "name,score\n  김하나  , 88 \n")
    assert load_scores(path) == ([("김하나", 88)], [])


# ==========================
# 예외 테스트
# ==========================

# 6. 존재하지 않는 파일
def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "missing.csv")


# 7. 헤더만 존재하는 파일
def test_header_only(tmp_path):
    path = make_csv(tmp_path, "name,score\n")
    assert load_scores(path) == ([], [])


# 8. 열이 하나인 경우
def test_missing_column(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나\n")
    assert load_scores(path) == (
        [], [(2, "김하나", "열 개수가 2가 아님")]
    )


# 9. 열이 세 개인 경우
def test_extra_column(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,88,90\n")
    assert load_scores(path) == (
        [], [(2, "김하나,88,90", "열 개수가 2가 아님")]
    )


# 10. 이름이 비어 있는 경우
def test_empty_name(tmp_path):
    path = make_csv(tmp_path, "name,score\n,88\n")
    assert load_scores(path) == (
        [], [(2, ",88", "이름이 비어 있음")]
    )


# 11. 점수가 비어 있는 경우
def test_empty_score(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,\n")
    assert load_scores(path) == (
        [], [(2, "김하나,", "점수가 비어 있음")]
    )


# 12. 점수가 정수가 아닌 경우
def test_non_integer_score(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,88.5\n")
    assert load_scores(path) == (
        [], [(2, "김하나,88.5", "점수가 정수가 아님")]
    )


# ==========================
# 경계값 테스트
# ==========================

# 13. 최솟값 0점
def test_min_score(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,0\n")
    assert load_scores(path) == ([("김하나", 0)], [])


# 14. 최댓값 100점
def test_max_score(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,100\n")
    assert load_scores(path) == ([("김하나", 100)], [])


# 15. 최솟값 미만 -1점
def test_below_min_score(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,-1\n")
    assert load_scores(path) == (
        [], [(2, "김하나,-1", "점수가 0~100 밖")]
    )


# 16. 최댓값 초과 101점
def test_above_max_score(tmp_path):
    path = make_csv(tmp_path, "name,score\n김하나,101\n")
    assert load_scores(path) == (
        [], [(2, "김하나,101", "점수가 0~100 밖")]
    )
