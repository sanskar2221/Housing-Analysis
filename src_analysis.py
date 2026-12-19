"""Housing market analysis. Run from anywhere: python src_analysis.py
Reads data/housing_listings_demo.csv (or a CSV beside this script) and writes CSVs and charts to reports/."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
src = next(p for p in (ROOT / "data" / "housing_listings_demo.csv", ROOT / "housing_listings_demo.csv") if p.exists())
df = pd.read_csv(src)
BANDS = ["Under ₹50L", "₹50L–₹1Cr", "₹1Cr–₹2Cr", "Above ₹2Cr"]
MIN_N = 30  # groups below this are flagged as small samples

# --- data quality checks (hard failures) ---
assert df.listing_id.is_unique, "Duplicate listing IDs"
assert df.notna().all().all(), "Missing values"
assert not df.drop(columns="listing_id").duplicated().any(), "Duplicate listings under different IDs"
assert (df.price_inr > 0).all() and (df.area_sqft > 0).all(), "Invalid price or area"
assert ((df.price_inr / df.area_sqft - df.price_per_sqft_inr).abs() <= 1).all(), "price_per_sqft_inr != price / area"
assert set(df.price_band) == set(BANDS), "Unexpected price bands"
edge = pd.cut(df.price_inr, [0, 5_000_000, 10_000_000, 20_000_000, float("inf")], labels=BANDS)  # upper edge inclusive
assert (edge.astype(str) == df.price_band).all(), "price_band does not match price"
assert df.groupby("locality").city.nunique().max() == 1, "Locality name used in more than one city"

# --- warnings (review, not failures) ---
iqr = df.price_per_sqft_inr.quantile([.25, .75]); hi = iqr[.75] + 1.5 * (iqr[.75] - iqr[.25])
print(f"Warnings: {(df.price_per_sqft_inr > hi).sum()} listings above the price/sq ft outlier fence; "
      f"{(df.area_sqft / df.bedrooms < 150).sum()} with under 150 sq ft per bedroom.")

out = ROOT / "reports"; out.mkdir(exist_ok=True)
agg = dict(listings=("listing_id", "count"), median_price_inr=("price_inr", "median"),
           median_price_per_sqft=("price_per_sqft_inr", "median"), median_area_sqft=("area_sqft", "median"))
city = df.groupby("city").agg(**agg).sort_values("median_price_inr", ascending=False)
loc = df.groupby(["city", "locality"]).agg(**agg).sort_values("median_price_per_sqft", ascending=False)
loc["small_sample"] = loc.listings < MIN_N
seg = df.groupby(["property_type", "furnishing"]).agg(**agg).sort_values("median_price_per_sqft", ascending=False)
band = df.groupby("price_band").size().reindex(BANDS).rename("listings").to_frame()
band["share_pct"] = (band.listings / band.listings.sum() * 100).round(1)
for name, t in (("city", city), ("locality", loc), ("segment", seg), ("price_band", band)):
    t.round(0 if name != "price_band" else 1).to_csv(out / f"{name}_summary.csv")

city.median_price_inr.sort_values().plot(kind="barh", title="Median Listing Price by City")
plt.xlabel("Median price (INR)"); plt.tight_layout(); plt.savefig(out / "median_price_by_city.png", dpi=160); plt.close()
band.listings.plot(kind="bar", title="Listings by Price Band", rot=0)
plt.ylabel("Number of listings"); plt.tight_layout(); plt.savefig(out / "listings_by_price_band.png", dpi=160); plt.close()
loc.median_price_per_sqft.sort_values().tail(15).plot(kind="barh", title="Top 15 Localities by Median Price per Sq Ft", figsize=(8, 6))
plt.tight_layout(); plt.savefig(out / "top_localities_price_per_sqft.png", dpi=160); plt.close()

print(f"Checks passed on {len(df)} listings, {df.city.nunique()} cities, {len(loc)} localities")
print(city.round(0).to_string()); print(band.to_string())
