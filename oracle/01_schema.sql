CREATE TABLE av_stage (
 line_id NUMBER PRIMARY KEY, order_id VARCHAR2(30) NOT NULL, order_date DATE NOT NULL,
 yr CHAR(4), ym CHAR(7), customer_id VARCHAR2(20) NOT NULL, segment VARCHAR2(40) NOT NULL,
 region VARCHAR2(20) NOT NULL, product_key NUMBER NOT NULL, product_id VARCHAR2(30) NOT NULL,
 category VARCHAR2(40) NOT NULL, product_name VARCHAR2(500 CHAR) NOT NULL,
 sales NUMBER(16,4) NOT NULL CHECK(sales>=0)
);
CREATE TABLE av_customer(customer_id VARCHAR2(20) PRIMARY KEY,segment VARCHAR2(40) NOT NULL);
CREATE TABLE av_product(product_key NUMBER PRIMARY KEY,product_id VARCHAR2(30),product_name VARCHAR2(500 CHAR),category VARCHAR2(40));
CREATE TABLE av_calendar(order_date DATE PRIMARY KEY,ym CHAR(7),yr CHAR(4));
CREATE TABLE av_region(region VARCHAR2(20) PRIMARY KEY);
CREATE TABLE av_fact(
 line_id NUMBER PRIMARY KEY, order_id VARCHAR2(30) NOT NULL,
 order_date DATE NOT NULL REFERENCES av_calendar(order_date),
 customer_id VARCHAR2(20) NOT NULL REFERENCES av_customer(customer_id),
 product_key NUMBER NOT NULL REFERENCES av_product(product_key),
 region VARCHAR2(20) NOT NULL REFERENCES av_region(region),
 sales NUMBER(16,4) NOT NULL CHECK(sales>=0)
);
