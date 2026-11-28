-- MySQL / PostgreSQL-friendly. Load trade_data.csv into table trade_data (cleaned).
-- Q1. Total trade value, profit, orders
SELECT COUNT(*) orders, ROUND(SUM(trade_value_usd),0) total_value,
       ROUND(SUM(profit_usd),0) total_profit,
       ROUND(100*SUM(profit_usd)/SUM(trade_value_usd),2) margin_pct
FROM trade_data WHERE status <> 'Cancelled';

-- Q2. Export vs Import value by year (trade balance)
SELECT EXTRACT(YEAR FROM order_date) yr,
  SUM(CASE WHEN trade_type='Export' THEN trade_value_usd END) exports,
  SUM(CASE WHEN trade_type='Import' THEN trade_value_usd END) imports,
  SUM(CASE WHEN trade_type='Export' THEN trade_value_usd ELSE -trade_value_usd END) trade_balance
FROM trade_data WHERE status <> 'Cancelled' GROUP BY 1 ORDER BY 1;

-- Q3. Top 5 partner countries by value
SELECT country, ROUND(SUM(trade_value_usd),0) value
FROM trade_data WHERE status <> 'Cancelled' GROUP BY country ORDER BY value DESC LIMIT 5;

-- Q4. Top 3 products per category (window function)
SELECT * FROM (
  SELECT category, product, SUM(trade_value_usd) value,
         RANK() OVER (PARTITION BY category ORDER BY SUM(trade_value_usd) DESC) rnk
  FROM trade_data GROUP BY category, product) t WHERE rnk <= 3;

-- Q5. Month-over-month growth
WITH m AS (
  SELECT DATE_TRUNC('month', order_date) mth, SUM(trade_value_usd) v
  FROM trade_data GROUP BY 1)
SELECT mth, v, ROUND(100*(v-LAG(v) OVER (ORDER BY mth))/LAG(v) OVER (ORDER BY mth),2) mom_pct FROM m;
-- (MySQL: use DATE_FORMAT(order_date,'%Y-%m-01') instead of DATE_TRUNC)

-- Q6. Port performance: avg delivery days + delay rate
SELECT port, ROUND(AVG(delivery_days),1) avg_days,
  ROUND(100*SUM(CASE WHEN status='Delayed' THEN 1 ELSE 0 END)/COUNT(*),2) delay_pct
FROM trade_data GROUP BY port ORDER BY delay_pct DESC;

-- Q7. Shipping cost as % of value by mode
SELECT shipping_mode, ROUND(100*SUM(shipping_cost_usd)/SUM(trade_value_usd),2) cost_pct
FROM trade_data GROUP BY shipping_mode;

-- Q8. Low-margin products (margin < 8%) needing review
SELECT product, ROUND(100*SUM(profit_usd)/SUM(trade_value_usd),2) margin_pct
FROM trade_data GROUP BY product HAVING 100*SUM(profit_usd)/SUM(trade_value_usd) < 8;
