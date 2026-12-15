# Sales Performance Dashboard

**Aman Verma · B.Tech CSE, 2nd Year · 2500320100163**

## Present the project

Open **Aman_Verma_Report.pdf** in full-screen mode. Page 3 shows the star schema. Page 7 covers verification. See **Speaking_notes.md** for a short walkthrough and questions.

Open **powerbi/Sales.pbix** in Power BI Desktop. All data is embedded. Four slicers control year, region, category and customer segment. Pick West and check that the order count changes to 1,587. Clear the slicer, hover over the monthly chart, enable drill mode and select a month to see order dates. Use the up arrow to return.

Open **Dashboard.html** directly in Chrome or Edge for an offline alternative. Select a point to see daily results and a product to inspect the largest matching lines. Export selection downloads the filtered rows.

## Business question

Did revenue grow because customers placed more orders or spent more per order? Which regions and products should a retail manager investigate first?

Sales rose 20.3% in 2018. Orders rose 28.3% and average order value fell 6.2%. West generated the most sales, while East recorded the highest average order value. Compare the regions’ category mix before testing bundles. Costs and margins are unavailable.

## Reproduce the analysis

Use Python 3.11 or newer with pandas. From the extracted project folder run

    python -m pip install -r requirements.txt
    python build.py
    python tests/check.py
    python powerbi_build.py

The input is [Rohit Sahoo’s Superstore Sales Dataset](https://www.kaggle.com/datasets/rohitsahoo/sales-forecasting), file data/train.csv. Dates use day/month/year. Sales are treated as USD. The Python script writes clean.csv, rejected.csv, Month.csv and Product.csv in data and rebuilds the offline dashboard. It excludes records with missing analytical fields, duplicate line IDs, invalid dates or negative sales. Postal codes are optional. The original file is preserved.

The Power BI generator rewrites the PBIP source using the current cleaned CSV. Open powerbi/Sales.pbip, choose Refresh now and save as a new PBIX. The supplied PBIX is a saved snapshot. Run powerbi/Verify.dax in DAX query view to reproduce the four-decimal comparison. The top ten rank uses product name and the selected filters. Month uses YYYY-MM for chronological sorting.

## Oracle setup

Use an empty practice schema with CREATE TABLE, CREATE VIEW and tablespace quota. From the project root, use SQL*Plus or SQL Developer to run oracle/01_schema.sql. Then run SQL*Loader from the project root, replacing the login and service name with your own. Enter the password when prompted.

    sqlldr userid=student@service control=oracle/load.ctl log=load.log

Check for 9,800 loaded records and zero rejections. Use an English numeric locale with a decimal point. In the same schema run oracle/02_load_views.sql and then oracle/03_analysis.sql. The final result should show PASS for the source row count and a sales variance within 0.1%. The loader expects empty tables. The AV_SALES view joins the fact to all dimensions. LAG compares adjacent months and ROW_NUMBER ranks products.

## Validation

The CSV, pandas output, Power BI DAX and local SQL checks agree on 9,800 lines, 4,922 orders, 793 customers and $2,261,536.7827 revenue. Average order value is $459.48. The West slicer was checked in Power BI. Native Oracle execution remains unverified. tests/check.py runs the schema, joins, views and queries in memory with SQLite, adapting Oracle character-length syntax and loading with Python. It checks 48 monthly amounts and ten product totals, injected data errors and the exact embedded Power Query bytes.

Optional browser checks require Node.js, Playwright and Chrome. With playwright available, run node tests/browser.cjs to test interactions and regenerate docs/Dashboard.png, then node tests/print.cjs to render docs/Report.html to PDF.
