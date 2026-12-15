OPTIONS (SKIP=1, ERRORS=0)
LOAD DATA
CHARACTERSET AL32UTF8
INFILE 'data/clean.csv'
INSERT INTO TABLE av_stage
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
(line_id INTEGER EXTERNAL, order_id, order_date DATE "YYYY-MM-DD", yr, ym, customer_id,
 segment, region, product_key INTEGER EXTERNAL, product_id, category, product_name CHAR(1000),
 sales DECIMAL EXTERNAL)
