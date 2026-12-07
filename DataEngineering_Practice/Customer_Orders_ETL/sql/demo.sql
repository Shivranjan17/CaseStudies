

-- show databases;

-- create database customer_order_DB;
-- use customer_order_DB;
-- show tables;
-- select * from customer_orders;

-- SELECT *
-- FROM customer_orders
-- ORDER BY order_amount DESC
-- LIMIT 5;

-- SELECT product_category,SUM(order_amount) AS revenue
-- FROM customer_orders
-- GROUP BY product_category;


-- SELECT state,COUNT(*) AS total_orders FROM customer_orders
-- GROUP BY state;



-- SELECT customer_segment,AVG(order_amount) AS avg_order_value
-- FROM customer_orders
-- GROUP BY customer_segment;