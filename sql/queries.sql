-- Duka Electronics Capstone (Track A) — SQL Queries (SQLite)

-- Q1: JOIN — Revenue by customer segment and channel
SELECT c.segment, o.channel, COUNT(o.order_id) AS order_count, SUM(o.revenue) AS total_revenue, ROUND(AVG(o.revenue), 2) AS avg_order_value
FROM orders o INNER JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.segment, o.channel ORDER BY total_revenue DESC;

-- Q2: GROUP BY with HAVING — Branches generating >= KES 18,000,000
SELECT o.branch, c.region, COUNT(o.order_id) AS order_count, SUM(o.revenue) AS total_revenue
FROM orders o LEFT JOIN customers c ON o.customer_id = c.customer_id
GROUP BY o.branch, c.region HAVING SUM(o.revenue) >= 18000000 ORDER BY total_revenue DESC;

-- Q3: WINDOW FUNCTION — Monthly revenue with LAG MoM growth and running total
WITH m AS (SELECT SUBSTR(order_date, 1, 7) AS order_month, SUM(revenue) AS monthly_revenue FROM orders GROUP BY SUBSTR(order_date, 1, 7))
SELECT order_month, monthly_revenue, LAG(monthly_revenue) OVER (ORDER BY order_month) AS prev_month_revenue,
       SUM(monthly_revenue) OVER (ORDER BY order_month) AS cumulative_revenue
FROM m ORDER BY order_month;

-- Q4: Product share within branch using partition window sum
SELECT branch, product, SUM(revenue) AS product_revenue,
       ROUND(SUM(revenue) * 100.0 / SUM(SUM(revenue)) OVER (PARTITION BY branch), 2) AS pct_branch_rev
FROM orders GROUP BY branch, product ORDER BY branch, product_revenue DESC;

-- Q5: Customer repeat rate by acquisition channel
WITH co AS (SELECT customer_id, COUNT(order_id) AS freq, SUM(revenue) AS spend FROM orders WHERE known_customer = 1 GROUP BY customer_id)
SELECT c.acquisition_channel, COUNT(co.customer_id) AS buyers, SUM(CASE WHEN co.freq >= 2 THEN 1 ELSE 0 END) AS repeat_buyers
FROM co JOIN customers c ON co.customer_id = c.customer_id GROUP BY c.acquisition_channel;
