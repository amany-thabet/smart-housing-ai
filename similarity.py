import pandas as pd


def compute_similarity_features(work: pd.DataFrame, student: dict) -> pd.DataFrame:
    df = work.copy()
    budget = student["budget"]
    towns = student.get("towns", [])
    furnished = student.get("furnished")
    min_bedrooms = student.get("min_bedrooms", 1)

    df["price_score"] = df["price_per_bedroom"] / budget
    df["town_score"] = df["town"].isin(towns).astype(int)
    df["furnished_score"] = (df["furnished"] == furnished).astype(int)
    df["bedrooms_score"] = (df["bedrooms_filled"] >= min_bedrooms).astype(int)
    return df
