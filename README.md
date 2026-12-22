# Ecommerce Sales Analytics Dashboard

![Dashboard screenshot](dashboard_screenshot.png)

Interactive sales analytics project featuring a responsive navy-blue dashboard, a reusable cleaning script, and SQL analysis queries. Built for a data analytics portfolio.

## Live demo

After enabling GitHub Pages, add your link here:

`https://YOUR-USERNAME.github.io/Ecommerce-Sales-Portfolio/`

## Explore the dashboard

**Open `index.html` in any modern browser.** No installation or internet connection is needed. The dashboard embeds the transaction snapshot and runs entirely in your browser.

### Dashboard features
- 4 KPI cards: revenue, profit, distinct order count, profit margin
- Monthly revenue and profit trends
- Sales by category and by region
- Payment-mode share
- Year, region, and category filters
- Recent orders table with keyword search
- Export the filtered dataset to CSV

## Files

| File | Purpose |
| --- | --- |
| `index.html` | Interactive dashboard and GitHub Pages homepage |
| `dashboard_screenshot.png` | Screenshot of the working dashboard |
| `sales_data_clean.csv` | Cleaned source dataset with customer names excluded |
| `clean_data.py` | Validation, null handling, deduplication, and privacy-conscious cleaning |
| `build_dashboard.py` | Rebuilds `index.html` from `sales_data_clean.csv` |
| `load_sqlite.py` | Loads the cleaned CSV into SQLite |
| `analysis_queries.sql` | Ten SQL analyses covering trends, profit, regions, and products |
| `README.md` | Project documentation |

## Dataset

The original dataset contains 5,000 ecommerce transactions, dated **2023-10-04 to 2025-10-03**. Its filename mentions 2024–2025, but the actual records include 2023. The cleaned, shared version excludes **Customer Name** to avoid publishing customer names. Source data has 14 columns; the cleaned file has 13.

Source totals before filtering:
- Sales: 533,666,024.35
- Profit: 79,708,734.91
- Quantity: 14,963

**Currency note:** The source contains no explicit currency field; the dashboard assumes INR (₹) for display, not as a verified fact.

## Rebuild from your own input CSV

Install pandas once:

```bash
python -m pip install pandas
```

Clean the original CSV (keep the original raw file private):

```bash
python clean_data.py Ecommerce_Sales_Data_2024_2025.csv sales_data_clean.csv
```

Build the dashboard from the cleaned records:

```bash
python build_dashboard.py
```

Open `index.html` to review the updated dashboard. The HTML is a **snapshot**, so changing the CSV does not update the page until you rebuild it.

## Run SQL analyses

Generate a local SQLite database (Python standard library only):

```bash
python load_sqlite.py
```

Open `ecommerce_sales.db` in a SQLite tool and run queries from `analysis_queries.sql`.

## Publish to GitHub Pages

1. Create a **public** GitHub repository called `Ecommerce-Sales-Portfolio`.
2. Upload the contents of this folder **at the repository root**, including `index.html`.
3. Open your repository's **Settings → Pages**.
4. Under **Build and deployment**, select **Deploy from a branch**.
5. Select branch **main**, folder **/(root)**, and click **Save**.
6. Find the published URL under **Settings → Pages**. A typical project URL is `https://YOUR-USERNAME.github.io/Ecommerce-Sales-Portfolio/`.
7. Replace the placeholder in the Live demo section of this README with your real URL.

> **Privacy:** GitHub Pages is publicly accessible. Check the embedded data and CSV before publishing. The bundled cleaned CSV and HTML omit the `Customer Name` field, but still show order IDs, cities, sales figures, and product categories.

## Dashboard definitions

- Total Sales = sum of Sales
- Total Profit = sum of Profit
- Orders = distinct Order ID count
- Profit Margin = `(Profit / Sales) × 100`
- Search filters only the 12-row recent-orders table; dropdown filters affect all charts and CSV exports.
- Display uses lakh (L) and crore (Cr) abbreviations.

## Tech stack

Python · pandas · SQLite · SQL · HTML · CSS · JavaScript · GitHub Pages

## License and ownership

The dashboard code is presented as a portfolio example. Confirm you have permission to publicly share the underlying dataset and its non-name transaction details before deploying.
