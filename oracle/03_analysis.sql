SELECT COUNT(*) AS line_count, COUNT(DISTINCT order_id) AS orders,
 COUNT(DISTINCT customer_id) AS customers, SUM(sales) AS revenue,
 ROUND(SUM(sales)/NULLIF(COUNT(DISTINCT order_id),0),2) AS avg_order FROM av_sales;
SELECT ym,revenue,previous_month,revenue-previous_month AS change_usd FROM av_monthly ORDER BY ym;
SELECT * FROM av_ranked WHERE position_no<=10 ORDER BY position_no;
SELECT region,SUM(sales) AS revenue,COUNT(DISTINCT order_id) AS orders FROM av_sales GROUP BY region ORDER BY revenue DESC;
SELECT category,segment,SUM(sales) AS revenue FROM av_sales GROUP BY category,segment ORDER BY revenue DESC;
SELECT COUNT(*) AS line_count, SUM(sales) AS revenue,
 100*ABS(SUM(sales)-2261536.7827)/2261536.7827 AS variance_pct,
 CASE WHEN COUNT(*)=9800 AND ABS(SUM(sales)-2261536.7827)<=2261.5367827 THEN 'PASS' ELSE 'CHECK' END AS result FROM av_sales;
