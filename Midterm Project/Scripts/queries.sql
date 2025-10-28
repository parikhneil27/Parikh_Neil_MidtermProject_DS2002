.headers on
.mode column

-- 1) Revenue by year
SELECT d.Year, ROUND(SUM(f.LineTotalNet), 2) AS total_sales
FROM fact_sales f
JOIN dim_date d ON d.Date = f.InvoiceDate
GROUP BY d.Year
ORDER BY d.Year;

-- 2) Top 5 customers by spend
SELECT c.FirstName, c.LastName,
       COALESCE(c.loyalty_status,'(none)') AS loyalty,
       ROUND(SUM(f.LineTotalNet), 2) AS total_spent
FROM fact_sales f
JOIN dim_customer c ON c.CustomerId = f.CustomerId
GROUP BY c.CustomerId
ORDER BY total_spent DESC
LIMIT 5;

-- 3) Sales by country
SELECT c.Country, ROUND(SUM(f.LineTotalNet), 2) AS total_sales
FROM fact_sales f
JOIN dim_customer c ON c.CustomerId = f.CustomerId
GROUP BY c.Country
ORDER BY total_sales DESC;

-- 4) Sales by year and country (joins 3 tables: fact + date + customer)
SELECT d.Year, c.Country, ROUND(SUM(f.LineTotalNet), 2) AS total_sales
FROM fact_sales f
JOIN dim_date d ON d.Date = f.InvoiceDate
JOIN dim_customer c ON c.CustomerId = f.CustomerId
GROUP BY d.Year, c.Country
ORDER BY d.Year, total_sales DESC;


