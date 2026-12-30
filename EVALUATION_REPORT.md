# Evaluation Report (Offline / Synthetic)

## Setup
- Dataset: `apartments_rent_cairo_giza.csv` (14,527 rows x 22 columns)
- Evaluation set: 200 synthetic student profiles (`seed=42`), `top_n=5` (1,000 total recommendations)

## Key Metrics
- Students with 0 results (strict `recommend`): `0`
- Area match rate (`area`): `1.00`
- Furnishing match rate (`furn`): `0.97`
- Bedrooms match rate (`beds`): `1.00`
- Budget compliance (all results within budget): `True`
- Average score (`avg_score`): `0.98`
- Catalog coverage: `2.93%` (`425` unique listings out of `14,527`)

## Notes & Limitations
- `cheap` (`price_egp < 8000`) is near `0.00` due to market prices and extreme outliers in `price_per_bedroom` (max up to `35,000,000` vs median `22,667`).
- Evaluation is offline and synthetic; real click/save logs are needed for online ranking metrics.
