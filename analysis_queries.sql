-- Ecommerce sales reporting queries for SQLite 3.
-- Import sales_data_clean.csv into table sales using your SQL client,
-- or run: python load_sqlite.py
-- "Sales" and "Profit" are amounts, assumed INR for presentation.

-- 1. Overall performance
SELECT COUNT(DISTINCT order_id) AS total_orders,
       ROUND(SUM(sales),2) AS total_sales,
       ROUND(SUM(profit),2) AS total_profit,
       ROUND(100.0 * SUM(profit)/NULLIF(SUM(sales),0),2) AS profit_margin_pct
FROM sales;

-- 2. Monthly sales and profits
SELECT SUBSTR(order_date,1,7) AS month,
       COUNT(*) AS orders, ROUND(SUM(sales),2) AS revenue,
       ROUND(SUM(profit),2) AS profit
FROM sales GROUP BY month ORDER BY month;

-- 3. Sales by category
SELECT category, COUNT(*) AS orders, ROUND(SUM(sales),2) AS revenue,
       ROUND(SUM(profit),2) AS profit
FROM sales GROUP BY category ORDER BY revenue DESC;

-- 4. Region-level performance
SELECT region, COUNT(*) AS orders,
       ROUND(SUM(sales),2) AS revenue,
       ROUND(SUM(profit),2) AS profit
FROM sales GROUP BY region ORDER BY revenue DESC;

-- 5. Top 10 cities by sales
SELECT city, region, COUNT(*) AS orders,
       ROUND(SUM(sales),2) AS revenue
FROM sales GROUP BY city,region ORDER BY revenue DESC LIMIT 10;

-- 6. Payment mode distribution
SELECT payment_mode, COUNT(*) AS orders,
       ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM sales),2) AS share_pct
FROM sales GROUP BY payment_mode ORDER BY orders DESC;

-- 7. Best-selling subcategories
SELECT category, sub_category, SUM(quantity) AS units,
       ROUND(SUM(sales),2) AS revenue
FROM sales GROUP BY category, sub_category ORDER BY revenue DESC LIMIT 10;

-- 8. Year-over-year sales summary
SELECT SUBSTR(order_date,1,4) AS year,
       COUNT(*) AS orders, ROUND(SUM(sales),2) AS revenue,
       ROUND(SUM(profit),2) AS profit
FROM sales GROUP BY year ORDER BY year;

-- 9. Discount versus contribution margin
SELECT discount AS discount_pct, COUNT(*) AS orders,
       ROUND(SUM(sales),2) AS revenue,
       ROUND(100.0*SUM(profit)/NULLIF(SUM(sales),0),2) AS profit_margin_pct
FROM sales GROUP BY discount ORDER BY discount;

-- 10. Quarterly metrics
SELECT SUBSTR(order_date,1,4) AS year,
       ((CAST(SUBSTR(order_date,6,2) AS INTEGER)-1)/3 + 1) AS quarter,
       COUNT(*) AS orders, ROUND(SUM(sales),2) AS revenue
FROM sales GROUP BY year,quarter ORDER BY year,quarter;
