import pandas as pd

df = pd.read_csv("scores_2026.csv")

print("전체 행과 열:", df.shape)
print("점수 빈칸:", df["점수"].isna().sum())
print("중복 행:", df.duplicated().sum())
print("반 종류:", df["반"].unique())
print("과목 종류:", df["과목"].unique())
print("점수 통계:")
print(df["점수"].describe())
print("범위 밖 점수:", ((df["점수"] < 0) | (df["점수"] > 100)).sum())
def 정제(df):
    df = df.copy()
    print("시작:", len(df))

    # 1. 점수 빈칸 제거
    df = df.dropna(subset=["점수"])
    print("빈칸 제거:", len(df))

    # 2. 중복 행 제거
    df = df.drop_duplicates()
    print("중복 제거:", len(df))

    # 3. 반과 과목의 공백 제거
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()
    print("공백 제거:", len(df))

    # 4. 범위 밖 점수 제거
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("범위 밖 제거:", len(df))

    return df


df = 정제(df)

print("정제 후 데이터:", df.shape)
print("반 종류:", df["반"].unique())
print("과목 종류:", df["과목"].unique())
# 필터링
수학 = df[df["과목"] == "수학"]
print("수학 행 수:", len(수학))

# 응용: 1반이면서 90점 이상
우수 = df[(df["반"] == "1반") & (df["점수"] >= 90)]
print("1반 90점 이상 행 수:", len(우수))
# 반별 평균
반별 = df.groupby("반")["점수"].mean()
print("\n반별 평균:")
print(반별.round(2))

# 과목별, 반별 평균
과목반별 = df.groupby(["과목", "반"])["점수"].mean()
print("\n과목별, 반별 평균:")
print(과목반별.round(2))
# 반별 통계 분석
통계 = df.groupby("반")["점수"].agg(
    ["count", "mean", "median", "max"]
).round(2)

통계.columns = ["개수", "평균", "중앙값", "최댓값"]

print("\n반별 통계:")
print(통계)


# 반별 평균 함수 (나중에 pytest에서 사용)
def 반별평균(df):
    return df.groupby("반")["점수"].mean()
# 합계 일치 검증
print("\n합계 검증:")
print("그룹별 합계:", df.groupby("반")["점수"].sum().sum())
print("전체 합계:", df["점수"].sum())

# 개수 일치 검증
print("\n개수 검증:")
print("그룹별 개수:", df.groupby("반")["점수"].count().sum())
print("전체 개수:", len(df))

# 스팟 체크
스팟 = df[(df["반"] == "1반") & (df["과목"] == "수학")]["점수"]

print("\n스팟 체크:")
print("1반 수학 점수:", 스팟.tolist())
print("개수:", len(스팟))
print("합계:", 스팟.sum())
print("평균:", 스팟.mean())
# mini.csv 손계산 검증
print("\nmini.csv 검증:")

미니 = pd.read_csv("mini.csv")
미니정제 = 정제(미니)

print("정제 후 행 수:", len(미니정제))
print("반별 평균:")
print(반별평균(미니정제).round(2))