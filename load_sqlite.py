"""Load the cleaned CSV into a portable SQLite database.
Usage: python load_sqlite.py
"""
import csv, sqlite3
from pathlib import Path
root=Path(__file__).resolve().parent
src=root/'sales_data_clean.csv'
rows=list(csv.DictReader(src.open(encoding='utf-8-sig',newline='')))
with sqlite3.connect(root/'ecommerce_sales.db') as db:
    db.executescript('''DROP TABLE IF EXISTS sales;
CREATE TABLE sales (
 order_id INTEGER PRIMARY KEY, order_date TEXT NOT NULL,
 region TEXT, city TEXT, category TEXT, sub_category TEXT, product_name TEXT,
 quantity INTEGER, unit_price REAL, discount REAL, sales REAL, profit REAL,
 payment_mode TEXT
);''')
    sql='INSERT INTO sales VALUES ('+', '.join(['?']*13)+')'
    db.executemany(sql,[(r['Order ID'],r['Order Date'],r['Region'],r['City'],r['Category'],
        r['Sub-Category'],r['Product Name'],r['Quantity'],r['Unit Price'],r['Discount'],
        r['Sales'],r['Profit'],r['Payment Mode']) for r in rows])
    db.commit()
print(f'Created ecommerce_sales.db with {len(rows)} rows')
