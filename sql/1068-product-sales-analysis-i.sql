# Write your MySQL query statement below
SELECT p.Product_name,s.year,s.price 
FROM Sales s
INNER JOIN Product p
ON s.Product_id=p.Product_id;
