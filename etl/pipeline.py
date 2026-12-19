import json
import numpy as np
import pandas as pd
from sqlalchemy import create_engine, inspect, text
from config import RAW_DATA_PATH, OUTPUT_DIR, DATABASE_URL

REQUIRED = ["listing_id", "city", "locality", "property_type", "furnishing",
            "area_sqft", "bedrooms", "price_inr"]

def clean_data(source):
    if not source.exists():
        raise FileNotFoundError(
            f"Input CSV not found: {source}. Check RAW_DATA_PATH in .env."
        )
    raw = pd.read_csv(source)
    missing = [c for c in REQUIRED if c not in raw.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df = raw.drop_duplicates(subset=["listing_id"]).copy()
    for col in ["area_sqft", "bedrooms", "price_inr"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["listing_id", "city", "locality", "property_type",
                           "furnishing", "area_sqft", "price_inr"])
    df = df[(df["area_sqft"] > 0) & (df["price_inr"] > 0)].copy()
    df["bedrooms"] = df["bedrooms"].fillna(0).astype(int)
    df["price_per_sqft_inr"] = (df["price_inr"] / df["area_sqft"]).round(2)

    bins = [0, 5_000_000, 10_000_000, 20_000_000, np.inf]
    labels = ["Under ₹50L", "₹50L–₹1Cr", "₹1Cr–₹2Cr", "Above ₹2Cr"]
    df["price_band"] = pd.cut(
        df["price_inr"], bins=bins, labels=labels,
        include_lowest=True, right=True
    ).astype(str)
    df["etl_loaded_at"] = pd.Timestamp.utcnow().isoformat()
    return raw, df

def build_marts(df):
    city = (df.groupby("city", as_index=False)
              .agg(listing_count=("listing_id", "count"),
                   median_price_inr=("price_inr", "median"),
                   median_price_per_sqft=("price_per_sqft_inr", "median"),
                   median_area_sqft=("area_sqft", "median")))
    locality = (df.groupby(["city", "locality"], as_index=False)
                  .agg(listing_count=("listing_id", "count"),
                       median_price_inr=("price_inr", "median"),
                       median_price_per_sqft=("price_per_sqft_inr", "median"),
                       median_area_sqft=("area_sqft", "median")))
    locality["sample_flag"] = np.where(
        locality["listing_count"] < 30, "Small sample", "OK"
    )
    return city, locality

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    raw, df = clean_data(RAW_DATA_PATH)
    city, locality = build_marts(df)

    df.to_csv(OUTPUT_DIR / "housing_clean.csv", index=False)
    city.to_csv(OUTPUT_DIR / "city_mart.csv", index=False)
    locality.to_csv(OUTPUT_DIR / "locality_mart.csv", index=False)

    engine = create_engine(DATABASE_URL)
    # Append after clearing rows, instead of replace, so existing MySQL
    # primary keys and constraints are not dropped on each ETL run.
    with engine.begin() as conn:
        inspector = inspect(conn)
        for table in ("housing_listings", "city_mart", "locality_mart"):
            if inspector.has_table(table):
                conn.execute(text(f"DELETE FROM {table}"))
        df.to_sql("housing_listings", conn, if_exists="append", index=False)
        city.to_sql("city_mart", conn, if_exists="append", index=False)
        locality.to_sql("locality_mart", conn, if_exists="append", index=False)

    report = {
        "source_rows": int(len(raw)),
        "clean_rows": int(len(df)),
        "duplicate_listing_ids": int(raw["listing_id"].duplicated().sum()),
        "cities": int(df["city"].nunique()),
        "localities": int(df["locality"].nunique()),
        "median_price_inr": float(df["price_inr"].median())
    }
    (OUTPUT_DIR / "quality_report.json").write_text(
        json.dumps(report, indent=2), encoding="utf-8"
    )
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
