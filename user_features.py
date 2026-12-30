def build_user_features(student, favorites=None, browsing_history=None):
    favorites = favorites or []
    browsing_history = browsing_history or []

    return {
        "budget": student.get("budget"),
        "towns": student.get("towns", []),
        "furnished": student.get("furnished"),
        "min_bedrooms": student.get("min_bedrooms", 1),
        "favorites_count": len(favorites),
        "history_count": len(browsing_history),
        "is_cold_start": (
            len(favorites) == 0
            and len(browsing_history) == 0
            and not student.get("budget")
        ),
    }


def cold_start_recommend(work, top_n=5):
    clean = work[~work["maybe_daily"]].copy()
    if "price_per_bedroom" in clean.columns:
        clean = clean[clean["price_per_bedroom"].notna()].copy()
    popular = clean.sort_values("price_per_bedroom", ascending=True).head(top_n)
    return [
        {
            "property_id": row["listing_id"],
            "score": 0.5,
            "reasons": ["Popular / affordable cold-start option"],
        }
        for _, row in popular.iterrows()
    ]
