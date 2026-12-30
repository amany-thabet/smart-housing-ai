from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd

from property_features import prepare_properties
from scoring import recommend_with_fallback
from user_features import build_user_features, cold_start_recommend

app = FastAPI(title="Property Recommendation Engine")

RAW_DF = pd.read_csv("apartments_rent_cairo_giza.csv")
WORK_DF = prepare_properties(RAW_DF)


class RecommendationRequest(BaseModel):
    budget: float | None = None
    towns: list[str] = []
    furnished: str | None = None
    min_bedrooms: int = 1
    top_n: int = 5
    favorites: list[str] = []
    browsing_history: list[str] = []


@app.post("/recommendations")
def get_recommendations(req: RecommendationRequest):
    student = {
        "budget": req.budget,
        "towns": req.towns,
        "furnished": req.furnished,
        "min_bedrooms": req.min_bedrooms,
    }
    user_profile = build_user_features(student, req.favorites, req.browsing_history)

    if user_profile["is_cold_start"] or req.budget is None:
        results = cold_start_recommend(WORK_DF, top_n=req.top_n)
        return {
            "results": results,
            "budget_widened_by_percent": 0,
            "note": "Cold-start recommendations",
        }

    return recommend_with_fallback(WORK_DF, student, top_n=req.top_n)
