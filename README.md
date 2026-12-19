# Housing Market & Price Analysis: Business Analyst Project

> **Synthetic demo data.** The 1,200 listing records are generated to demonstrate an analytical workflow. They are not actual market data. Do not use the findings as actual market research.

**Dashboard:** Open `dashboard/index.html` in a browser (no build step). The dashboard uses `dashboard/data.js`, so it works locally without a server.
- Netlify: `netlify.toml` sets the publish directory to `dashboard`.
- GitHub Pages: the root `index.html` redirects to the dashboard.

## Project structure

| Path | Purpose |
|---|---|
| `dashboard/index.html` | Responsive housing analytics dashboard |
| `dashboard/styles.css` | Dashboard styling |
| `dashboard/app.js` | Filtering, aggregation, charts and tables |
| `dashboard/data.js` | Browser-ready synthetic listing data |
| `data/housing_listings_demo.csv` | 1,200 synthetic listings across 6 cities and 30 localities |
| `src_analysis.py` | Original data checks, summaries and charts |
| `etl/pipeline.py` | Python ETL pipeline and data-quality report |
| `sql/` | SQL analysis queries and MySQL table schema |
| `databricks/housing_etl_pyspark.py` | Databricks-ready PySpark starter workflow |
| `reports/` | Excel and PDF analysis outputs |

## Run the dashboard and original analysis

Open `dashboard/index.html` directly. To regenerate the original report outputs:

```bash
pip install pandas matplotlib
python src_analysis.py
```

The dashboard is plain HTML, CSS and JavaScript.

## Run the Python ETL

```bash
pip install -r requirements.txt
python etl/pipeline.py
```

By default, the pipeline reads `data/housing_listings_demo.csv` and writes cleaned data, city/locality marts and `quality_report.json` into `output/`. Optional settings can be supplied in a local `.env` file copied from `.env.example`.

### MySQL

Run `sql/schema_mysql.sql` once, set `DATABASE_URL` in `.env` to your MySQL connection string, then run the pipeline. The pipeline clears and reloads rows without dropping existing tables, preserving primary keys and constraints. Do not commit database credentials.

### Databricks / PySpark

Update the input path and catalog/schema/table names in `databricks/housing_etl_pyspark.py` before running it in a Databricks workspace. This starter script has not been executed in a Databricks workspace.

## Business questions

1. How do median price and price per sq ft differ by city?
2. Which localities look expensive within the sample?
3. How do property type and furnishing relate to price?
4. What share of listings falls in each affordability band?
5. What data-quality checks are needed before reporting?

## Method notes

- Medians are used for price, price per sq ft and area because high-value listings can skew averages.
- Price bands: Under ₹50L, ₹50L–₹1Cr, ₹1Cr–₹2Cr, Above ₹2Cr.
- Locality groups with fewer than 30 listings are flagged as small samples.

## Illustrative findings (demo data only)

Highest median price: Mumbai (₹1,56,30,000). Lowest: Chennai (₹80,95,000). Most common band: ₹50L–₹1Cr (525 of 1,200 listings, 43.8%).

## Limitations

- Asking prices only; there are no listing dates, coordinates or transaction prices, so no time trends or sale-price claims.
- Descriptive comparisons do not show causation.
- `dashboard/data.js` is a generated copy of the CSV; regenerate it if the source data changes.
- The Excel/PDF outputs are static report files and should be regenerated when source data changes.

## Resume-ready bullets

**Housing Market & Price Analysis | Excel, SQL, Python, HTML/JS**
- Analyzed 1,200 listings by city, locality, property type and furnishing to compare median prices, price per sq ft and affordability bands.
- Built SQL queries and a Python ETL workflow with data-quality checks, city/locality summary marts and small-sample flags.
- Developed an interactive dashboard to explore listing segments and communicate descriptive findings from synthetic demo data.
