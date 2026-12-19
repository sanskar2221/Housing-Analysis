-- Median price by city
SELECT city, COUNT(*) AS listings, ROUND(AVG(price_inr), 0) AS average_price,
       ROUND(AVG(price_per_sqft_inr), 0) AS avg_price_per_sqft
FROM housing_listings GROUP BY city ORDER BY average_price DESC;

-- Affordability mix
SELECT price_band, COUNT(*) AS listings,
       ROUND(100 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_pct
FROM housing_listings GROUP BY price_band;

-- Locality benchmarking; interpret small groups carefully
SELECT city, locality, COUNT(*) AS listings,
       ROUND(AVG(price_inr), 0) AS avg_price,
       ROUND(AVG(price_per_sqft_inr), 0) AS avg_price_per_sqft
FROM housing_listings GROUP BY city, locality
HAVING COUNT(*) >= 10 ORDER BY avg_price_per_sqft DESC;

-- Segment comparison
SELECT property_type, furnishing, COUNT(*) AS listings,
       ROUND(AVG(price_inr), 0) AS average_price
FROM housing_listings GROUP BY property_type, furnishing;
