from similarity import compute_similarity_features


def recommend(work, student, top_n=5):
    ok = work[
        (work["price_per_bedroom"] <= student["budget"]) & (~work["maybe_daily"])
    ].copy()

    ok = compute_similarity_features(ok, student)

    ok["score"] = (
        0.4 * ok["price_score"]
        + 0.3 * ok["town_score"]
        + 0.2 * ok["furnished_score"]
        + 0.1 * ok["bedrooms_score"]
    )

    top = ok.sort_values("score", ascending=False, kind="stable").head(top_n)

    results = []
    for _, row in top.iterrows():
        reasons = ["Within budget"]
        if row["town_score"] == 1:
            reasons.append("In your preferred area")
        if row["furnished_score"] == 1:
            reasons.append("Furnished")
        if row["bedrooms_score"] == 1:
            reasons.append("Enough bedrooms")
        results.append(
            {
                "property_id": row["listing_id"],
                "score": round(row["score"], 2),
                "reasons": reasons,
            }
        )
    return results


def recommend_with_fallback(work, student, top_n=5, steps=(0, 0.10, 0.20, 0.30)):
    extra = 0
    results = []
    for extra in steps:
        wider = dict(student)
        wider["budget"] = student["budget"] * (1 + extra)
        results = recommend(work, wider, top_n)
        if len(results) >= top_n:
            break

    price = work.set_index("listing_id")["price_per_bedroom"]
    for item in results:
        over = price[item["property_id"]] / student["budget"] - 1
        if over > 0:
            item["reasons"][0] = f"Above your budget by {round(over * 100)}%"

    if extra == 0:
        note = "Exact match"
    elif len(results) == 0:
        note = f"No matches even after widening the budget by {round(extra * 100)}%"
    else:
        note = f"Few matches in your budget, so we widened it by {round(extra * 100)}%"

    return {
        "results": results,
        "budget_widened_by_percent": round(extra * 100),
        "note": note,
    }
