# Housing Market & Price Analysis: Business Analyst Project

> **Synthetic demo data.** The 1,200 listing records are generated to demonstrate an analytical workflow. They are not actual market data. Replace them with a licensed public dataset before making real-world claims.

**Dashboard:** open `dashboard/index.html` in a browser (no build step). The dashboard uses a generated `dashboard/data.js` file so it also works from a local folder without a server. To host it free:
- **Netlify drag-and-drop:** unzip, then drag the `dashboard` folder (or the whole project folder) onto app.netlify.com/drop. Do not drop the .zip itself.
- **Netlify from GitHub:** `netlify.toml` already sets the publish directory to `dashboard`.
- **GitHub Pages:** push the project; the root `index.html` redirects to the dashboard.

## Folder structure
| Path | What it is |
|---|---|
| `dashboard/index.html` | Responsive housing analytics dashboard with KPI cards, city comparisons, affordability mix, locality benchmarks and a searchable listing explorer |
| `dashboard/styles.css` | Dashboard layout, responsive styling and visual components |
| `dashboard/app.js` | Filtering, aggregation, charts, tables and display formatting |
| `dashboard/data.js` | Browser-ready copy of the synthetic CSV dataset used by the dashboard |
| `data/housing_listings_demo.csv` | 1,200 synthetic listings, 6 cities, 30 localities |
| `src_analysis.py` | Data checks, summary CSVs and charts → `reports/` |
| `sql/housing_analysis.sql` | City, locality, affordability, segment and QA queries (tested in DuckDB) |
| `reports/Housing_Market_Analysis.xlsx` | Raw data and summary tabs, with charts |
| `reports/Business_Analysis_Report.pdf` | Executive-style summary |

## Run

Open `dashboard/index.html` directly for the dashboard. To regenerate the analytical report files:

```
pip install pandas matplotlib
python src_analysis.py
```

The dashboard is plain HTML, CSS and JavaScript; no framework or build tool is required.

## Business questions
1. How do median price and price per sq ft differ by city?
2. Which localities look expensive within the sample?
3. How do property type and furnishing relate to price?
4. What share of listings falls in each affordability band?
5. What data-quality checks are needed before reporting?

## Method notes
- **Medians** are used for price, price per sq ft and area, because high-value listings skew averages. SQL, Python, Excel and the dashboard all agree on this.
- **Price bands** (upper edge inclusive): Under ₹50L, ₹50L–₹1Cr, ₹1Cr–₹2Cr, Above ₹2Cr.
- **Small samples:** locality or segment groups under 30 listings are flagged.

## Illustrative findings (demo data only)
Highest median price: Mumbai (₹1,56,30,000). Lowest: Chennai (₹80,95,000). Most common band: ₹50L–₹1Cr (525 of 1,200 listings, 43.8%).

## Limitations / next steps
- Asking prices only; there are no listing dates, coordinates or transaction prices, so no time trends or sale-price claims.
- Descriptive comparisons do not show causation.
- Validate duplicates, outliers, locality spelling and asking-vs-sale gaps on real data.
- The Excel file holds static values (no formulas); regenerate it when data changes.
- The PDF is the original summary; its figures were checked and match the data.
- `dashboard/data.js` is generated from the CSV. If the source CSV changes, regenerate this browser data file so dashboard results stay in sync.

## Resume-ready bullets (after reviewing and understanding the project)
**Housing Market & Price Analysis | Excel, SQL, Python, HTML/JS**
- Analyzed 1,200 listings by city, locality, property type and furnishing to compare median prices, price per sq ft and affordability bands.
- Wrote and tested SQL queries, an Excel workbook and a Python pipeline with automated data-quality checks, using medians and small-sample flags consistently across tools.
- Built an interactive filterable dashboard and translated findings into recommendations for validating market opportunities with verified listing data.
