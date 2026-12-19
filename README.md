# Habitat — Python / SQL / ETL upgrade

This add-on introduces a reproducible Python ETL pipeline, Pandas/NumPy cleaning and validation,
SQL analytics, and a Databricks-ready PySpark notebook. The existing dashboard UI is kept separate.

## Run locally
1. Copy the existing repository `data/housing_listings_demo.csv` into `../data/` relative to this folder,
   or set `RAW_DATA_PATH` in `.env`.
2. Create an environment and install dependencies:
   `python -m venv .venv` then activate it, then `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env`. The default uses a local SQLite database for an easy smoke test.
4. Run `python etl/pipeline.py`.
5. Review `output/quality_report.json`, `housing_clean.csv`, `city_mart.csv`, and `locality_mart.csv`.

## MySQL
Create the database using `sql/schema_mysql.sql`, set `DATABASE_URL` to a MySQL SQLAlchemy URL,
then rerun the pipeline. The pipeline creates/replaces its output tables.

## Databricks
`databricks/housing_etl_pyspark.py` is a notebook-ready Spark workflow. Update the input path,
catalog and schema placeholders before running it on a Databricks workspace. It has not been run
against a Databricks workspace as part of this package.

## Data note
The existing project describes its 1,200 listing dataset as synthetic/demo data. Do not present
its findings as actual market research or use them for real estate decisions.
