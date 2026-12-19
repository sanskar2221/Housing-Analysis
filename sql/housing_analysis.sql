-- Housing Market & Price Analysis
-- Assumed table: housing_listings (load data/housing_listings_demo.csv)
-- Medians are used throughout (robust to high-value listings) to match src_analysis.py and the Excel workbook.
-- Price bands: upper edge inclusive (a Rs 50,00,000 listing is "Under ₹50L").

-- 1. City-level pricing overview
SELECT city, COUNT(*) AS listing_count,
       ROUND(AVG(price_inr), 0) AS avg_price_inr,
       ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price_inr), 0) AS median_price_inr,
       ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price_per_sqft_inr), 0) AS median_price_per_sqft,
       ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY area_sqft), 0) AS median_area_sqft
FROM housing_listings GROUP BY city ORDER BY median_price_inr DESC;

-- 2. Locality benchmarking (groups under 30 listings are flagged: interpret cautiously)
SELECT city, locality, COUNT(*) AS listing_count,
       ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price_inr), 0) AS median_price_inr,
       ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price_per_sqft_inr), 0) AS median_price_per_sqft,
       CASE WHEN COUNT(*) < 30 THEN 'Small sample' ELSE '' END AS sample_flag
FROM housing_listings GROUP BY city, locality HAVING COUNT(*) >= 10
ORDER BY median_price_per_sqft DESC;

-- 3. Affordability mix (in price order)
SELECT price_band, COUNT(*) AS listings,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_pct
FROM housing_listings GROUP BY price_band
ORDER BY CASE price_band WHEN 'Under ₹50L' THEN 1 WHEN '₹50L–₹1Cr' THEN 2 WHEN '₹1Cr–₹2Cr' THEN 3 ELSE 4 END;

-- 4. Segment analysis (property type x furnishing)
SELECT property_type, furnishing, COUNT(*) AS listing_count,
       ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price_inr), 0) AS median_price_inr,
       ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price_per_sqft_inr), 0) AS median_price_per_sqft
FROM housing_listings GROUP BY property_type, furnishing ORDER BY median_price_per_sqft DESC;

-- 5. Data-quality checks (every *_issues column should be 0)
SELECT COUNT(*) AS rows_total,
       COUNT(*) - COUNT(DISTINCT listing_id) AS duplicate_ids,
       SUM(CASE WHEN price_inr <= 0 THEN 1 ELSE 0 END) AS invalid_prices,
       SUM(CASE WHEN area_sqft <= 0 THEN 1 ELSE 0 END) AS invalid_areas,
       SUM(CASE WHEN ABS(price_inr * 1.0 / area_sqft - price_per_sqft_inr) > 1 THEN 1 ELSE 0 END) AS unit_price_issues,
       SUM(CASE WHEN price_band <> CASE WHEN price_inr <= 5000000 THEN 'Under ₹50L'
                                        WHEN price_inr <= 10000000 THEN '₹50L–₹1Cr'
                                        WHEN price_inr <= 20000000 THEN '₹1Cr–₹2Cr'
                                        ELSE 'Above ₹2Cr' END THEN 1 ELSE 0 END) AS band_issues
FROM housing_listings;
