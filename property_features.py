import pandas as pd


def prepare_properties(df: pd.DataFrame) -> pd.DataFrame:
    work = df.copy()
    if "maybe_daily" in work.columns:
        work = work[~work["maybe_daily"].fillna(False)].copy()
    if "price_per_bedroom" in work.columns:
        work = work[work["price_per_bedroom"].notna()].copy()
    if "bedrooms_filled" in work.columns:
        work["bedrooms_filled"] = work["bedrooms_filled"].fillna(0)
    if "furnished" in work.columns:
        work["furnished"] = work["furnished"].fillna("NO")
    return work
