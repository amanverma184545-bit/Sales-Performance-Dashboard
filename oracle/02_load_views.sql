INSERT INTO av_customer SELECT DISTINCT customer_id,segment FROM av_stage;
INSERT INTO av_product SELECT DISTINCT product_key,product_id,product_name,category FROM av_stage;
INSERT INTO av_calendar SELECT DISTINCT order_date,ym,yr FROM av_stage;
INSERT INTO av_region SELECT DISTINCT region FROM av_stage;
INSERT INTO av_fact SELECT line_id,order_id,order_date,customer_id,product_key,region,sales FROM av_stage;
COMMIT;
CREATE VIEW av_sales AS
SELECT f.line_id, f.order_id, d.order_date, d.ym, d.yr, c.customer_id, c.segment, r.region,
 p.product_key,p.product_id,p.category,p.product_name,f.sales
FROM av_fact f JOIN av_customer c ON c.customer_id=f.customer_id
JOIN av_product p ON p.product_key=f.product_key
JOIN av_calendar d ON d.order_date=f.order_date
JOIN av_region r ON r.region=f.region;
CREATE VIEW av_monthly AS
SELECT ym, SUM(sales) AS revenue, LAG(SUM(sales)) OVER(ORDER BY ym) AS previous_month
FROM av_sales GROUP BY ym;
CREATE VIEW av_ranked AS
SELECT product_name, SUM(sales) AS revenue,
ROW_NUMBER() OVER(ORDER BY SUM(sales) DESC,product_name) AS position_no
FROM av_sales GROUP BY product_name;
