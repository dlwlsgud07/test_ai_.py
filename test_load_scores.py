import pytest
from load_scores import load_scores


# 정상 1: 일반 파일
def test_정상_파일을_읽는다():
    kept, skipped = load_scores("scores.csv")
    assert len(kept) == 5


# 정상 2: 빈 줄
def test_빈_줄은_건너뛴다(tmp_path):
    path = tmp_path / "blank.csv"
    path.write_text(
        "name,score\n김하나,88\n\n윤보람,64\n",
        encoding="utf-8"
    )
    kept, skipped = load_scores(path)
    assert kept == [("김하나", 88), ("윤보람", 64)]


# 정상 3: 이름에 쉼표 포함
def test_이름에_쉼표가_있어도_읽는다(tmp_path):
    path = tmp_path / "comma.csv"
    path.write_text(
        'name,score\n"최,네번",77\n',
        encoding="utf-8"
    )
    kept, skipped = load_scores(path)
    assert kept == [("최,네번", 77)]


# 예외 1: 없는 파일
def test_없는_파일이면_오류가_난다():
    with pytest.raises(FileNotFoundError):
        load_scores("missing.csv")


# 예외 2: 헤더만 있는 파일
def test_헤더만_있으면_빈_결과():
    kept, skipped = load_scores("empty.csv")
    assert kept == []
    assert skipped == []


# 경계값 3개: 0점, 100점, 101점
@pytest.mark.parametrize("score, valid", [
    (0, True),
    (100, True),
    (101, False)
])
def test_점수_경계값(tmp_path, score, valid):
    path = tmp_path / "boundary.csv"
    path.write_text(
        f"name,score\n김하나,{score}\n",
        encoding="utf-8"
    )
    kept, skipped = load_scores(path)
    assert (len(kept) == 1) == valid

    # 추가 테스트: 이름이 비어 있는 경우
def test_빈_이름은_건너뛴다(tmp_path):
    path = tmp_path / "empty_name.csv"
    path.write_text(
        "name,score\n,80\n",
        encoding="utf-8"
    )

    kept, skipped = load_scores(path)

    assert kept == []
    assert len(skipped) == 1