CREATE DATABASE IF NOT EXISTS habitat;
USE habitat;

CREATE TABLE IF NOT EXISTS housing_listings (
  listing_id VARCHAR(64) PRIMARY KEY,
  city VARCHAR(100) NOT NULL,
  locality VARCHAR(150) NOT NULL,
  property_type VARCHAR(80) NOT NULL,
  furnishing VARCHAR(50) NOT NULL,
  area_sqft DECIMAL(12,2) NOT NULL,
  bedrooms INT NOT NULL DEFAULT 0,
  price_inr DECIMAL(16,2) NOT NULL,
  price_per_sqft_inr DECIMAL(14,2) NOT NULL,
  price_band VARCHAR(40) NOT NULL,
  etl_loaded_at VARCHAR(40)
);

CREATE TABLE IF NOT EXISTS city_mart (
  city VARCHAR(100) PRIMARY KEY,
  listing_count INT NOT NULL,
  median_price_inr DECIMAL(16,2),
  median_price_per_sqft DECIMAL(14,2),
  median_area_sqft DECIMAL(12,2)
);

CREATE TABLE IF NOT EXISTS locality_mart (
  city VARCHAR(100) NOT NULL,
  locality VARCHAR(150) NOT NULL,
  listing_count INT NOT NULL,
  median_price_inr DECIMAL(16,2),
  median_price_per_sqft DECIMAL(14,2),
  median_area_sqft DECIMAL(12,2),
  sample_flag VARCHAR(30) NOT NULL,
  PRIMARY KEY (city, locality)
);
