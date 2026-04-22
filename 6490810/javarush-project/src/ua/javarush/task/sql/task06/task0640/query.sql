-- Write your code here:
SELECT s.product_id,
       s.sale_year AS first_year,
       s.quantity,
       s.price
FROM sales s
JOIN (
    SELECT product_id, MIN(sale_year) AS first_year
    FROM sales
    GROUP BY product_id
) f
ON s.product_id = f.product_id
AND s.sale_year = f.first_year;