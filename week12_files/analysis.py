import pandas as pd

def 정제(df):
    정제본 = df.copy()

    # 점수가 비어 있는 행을 삭제한다.
    정제본 = 정제본.dropna(subset=["점수"])
    print("점수 결측 행 삭제 후:", len(정제본))

    # 모든 열의 값이 같은 중복 행을 하나만 남긴다.
    정제본 = 정제본.drop_duplicates()
    print("중복 행 삭제 후:", len(정제본))

    # 반과 과목 값의 앞뒤 공백을 제거한다.
    정제본["반"] = 정제본["반"].str.strip()
    정제본["과목"] = 정제본["과목"].str.strip()
    print("공백 제거 후:", len(정제본))

    # 점수가 0 이상 100 이하인 행만 남긴다.
    정제본 = 정제본[정제본["점수"].between(0, 100)].copy()
    print("점수 범위 확인 후:", len(정제본))

    return 정제본

원본_df = pd.read_csv("scores_2026.csv")

# 2. 정제 함수 호출 및 결과 변수에 담기
정제된_df = 정제(원본_df)

# 3. 정제된 반/과목 고유값 확인
print("반 고유값:", sorted(정제된_df["반"].unique()))
print("과목 고유값:", sorted(정제된_df["과목"].unique()))

# 과목이 수학인 행만 남긴다.
수학_df = 정제된_df[정제된_df["과목"] == "수학"]
print("수학 행 수:", len(수학_df))

# 반별 점수 평균을 계산한다.
반별_평균 = 정제된_df.groupby("반")["점수"].mean()
print("반별 점수 평균:")
print(반별_평균)

# 과목과 반별 점수 평균을 계산한다.
과목_반별_평균 = 정제된_df.groupby(["과목", "반"])["점수"].mean()
print("과목·반별 점수 평균:")
print(과목_반별_평균)


def 반별평균(df):
    통계표 = df.groupby("반")["점수"].agg(
        개수="count",
        평균="mean",
        중앙값="median",
        최댓값="max",
    ).round(2)
    print(통계표)
    return 통계표["평균"]


반별_평균값 = 반별평균(정제된_df)

# mini.csv 손계산 대조용 실행
mini_정제 = 정제(pd.read_csv("mini.csv"))
print("\n[mini.csv 정제 후 행 수]:", len(mini_정제))
print("[mini.csv 반별 평균]")
print(반별평균(mini_정제))