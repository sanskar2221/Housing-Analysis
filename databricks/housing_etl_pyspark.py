# Databricks notebook source
# Upload housing_listings_demo.csv to a Unity Catalog volume or DBFS location,
# then set INPUT_PATH below. This is a Databricks-ready Spark ETL job.
from pyspark.sql import functions as F
from pyspark.sql.window import Window

INPUT_PATH = "/Volumes/<catalog>/<schema>/<volume>/housing_listings_demo.csv"
BRONZE_TABLE = "main.analytics.housing_bronze"
SILVER_TABLE = "main.analytics.housing_silver"
CITY_TABLE = "main.analytics.city_mart"

bronze = (spark.read.option("header", True).option("inferSchema", True)
          .csv(INPUT_PATH))
bronze.write.mode("overwrite").saveAsTable(BRONZE_TABLE)

silver = (bronze.dropDuplicates(["listing_id"])
          .withColumn("area_sqft", F.col("area_sqft").cast("double"))
          .withColumn("price_inr", F.col("price_inr").cast("double"))
          .filter((F.col("area_sqft") > 0) & (F.col("price_inr") > 0))
          .withColumn("price_per_sqft_inr",
                      F.round(F.col("price_inr") / F.col("area_sqft"), 2))
          .withColumn("price_band",
             F.when(F.col("price_inr") <= 5000000, "Under ₹50L")
              .when(F.col("price_inr") <= 10000000, "₹50L–₹1Cr")
              .when(F.col("price_inr") <= 20000000, "₹1Cr–₹2Cr")
              .otherwise("Above ₹2Cr")))
silver.write.mode("overwrite").saveAsTable(SILVER_TABLE)

city_mart = (silver.groupBy("city")
             .agg(F.count("*").alias("listing_count"),
                  F.expr("percentile_approx(price_inr, 0.5)").alias("median_price_inr"),
                  F.expr("percentile_approx(price_per_sqft_inr, 0.5)").alias("median_price_per_sqft")))
city_mart.write.mode("overwrite").saveAsTable(CITY_TABLE)
display(city_mart.orderBy(F.desc("median_price_inr")))
