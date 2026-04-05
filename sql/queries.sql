-- Query 1: Average gas price per year
SELECT strftime('%Y', date) AS year,
       ROUND(AVG(avg_canada_gas_price), 2) AS avg_price
FROM merged_data
GROUP BY year
ORDER BY year;

-- Query 2: Top 10 most expensive months
SELECT date, avg_canada_gas_price, wti_price_usd
FROM merged_data
ORDER BY avg_canada_gas_price DESC
LIMIT 10;

-- Query 3: Most expensive cities ranked
SELECT city, ROUND(AVG(price), 2) AS avg_price
FROM canada_gas
GROUP BY city
ORDER BY avg_price DESC;

-- Query 4: Months where oil was above $80 AND gas spiked
SELECT date, avg_canada_gas_price, wti_price_usd
FROM merged_data
WHERE wti_price_usd > 80
ORDER BY date;