CREATE DATABASE Day16SalesDB;

USE Day16SalesDB;

CREATE TABLE Sales
(
    order_id INT PRIMARY KEY,
    customer VARCHAR(50),
    category VARCHAR(50),
    product VARCHAR(100),
    price DECIMAL(12,2),
    quantity INT,
    order_date DATE,
    region VARCHAR(50),
    city VARCHAR(50)
);


INSERT INTO Sales
(order_id, customer, category, product, price, quantity, order_date, region, city)
VALUES
(101,'Asha','Electronics','Laptop',55000,1,'2026-01-10','South','Chennai'),
(102,'Ravi','Electronics','Mouse',800,2,'2026-01-15','South','Coimbatore'),
(103,'Meena','Furniture','Chair',3500,2,'2026-02-05','North','Delhi'),
(104,'Asha','Electronics','Keyboard',1500,1,'2026-02-10','South','Chennai'),
(105,'Kiran','Clothing','Shirt',1200,3,'2026-03-12','West','Mumbai'),
(106,'Ravi','Furniture','Table',8000,1,'2026-03-20','South','Coimbatore'),
(107,'Diya','Clothing','Shoes',2500,2,'2026-04-08','East','Kolkata'),
(108,'Meena','Electronics','Monitor',12000,1,'2026-04-15','North','Delhi'),
(109,'Asha','Furniture','Sofa',25000,1,'2026-05-01','South','Chennai'),
(110,'Arun','Clothing','Jacket',3000,2,'2026-05-18','West','Mumbai'),
(111,'Ravi','Electronics','Headphones',4000,1,'2026-06-11','South','Coimbatore'),
(112,'Diya','Furniture','Desk',6500,1,'2026-06-20','East','Kolkata'),
(113,'Kiran','Electronics','Tablet',18000,1,'2026-07-05','West','Mumbai'),
(114,'Asha','Clothing','Jeans',2200,2,'2026-07-17','South','Chennai'),
(115,'Arun','Electronics','Camera',35000,1,'2026-08-09','West','Mumbai'),
(116,'Meena','Furniture','Cupboard',15000,1,'2026-08-21','North','Delhi'),
(117,'Ravi','Clothing','TShirt',700,4,'2026-09-10','South','Coimbatore'),
(118,'Diya','Electronics','Smartwatch',9000,1,'2026-09-19','East','Kolkata'),
(119,'Kiran','Furniture','Bed',30000,1,'2026-10-03','West','Mumbai'),
(120,'Arun','Clothing','Shorts',900,2,'2026-10-14','West','Mumbai'),
(122,'Meena','Clothing','Scarf',500,2,'2026-11-05','North','Delhi'),
(123,'Ravi','Furniture','Shelf',4500,1,'2026-11-12','South','Coimbatore'),
(124,'Diya','Electronics','Printer',8500,1,'2026-12-01','East','Kolkata'),
(125,'Arun','Furniture','Bookshelf',7000,1,'2026-12-10','West','Mumbai');


USE Day16SalesDB;
GO

-- 1. REVENUE PER CATEGORY

SELECT
    category,
    SUM(price * quantity) AS total_revenue
FROM Sales
GROUP BY category
ORDER BY category;


-- 2. TOP 5 CUSTOMERS BY REVENUE

SELECT TOP 5
    customer,
    SUM(price * quantity) AS total_revenue
FROM Sales
GROUP BY customer
ORDER BY total_revenue DESC;


-- 3. HIGH AND LOW VALUE ORDERS

SELECT
    CASE
        WHEN price * quantity >= 10000 THEN 'High Value'
        ELSE 'Low Value'
    END AS order_type,
    COUNT(*) AS order_count
FROM Sales
GROUP BY
    CASE
        WHEN price * quantity >= 10000 THEN 'High Value'
        ELSE 'Low Value'
    END;


-- 4. MONTH-WISE SALES

SELECT
    FORMAT(order_date, 'yyyy-MM') AS sales_month,
    SUM(price * quantity) AS monthly_revenue
FROM Sales
GROUP BY FORMAT(order_date, 'yyyy-MM')
ORDER BY sales_month;


-- 5. REPEAT CUSTOMERS

SELECT
    customer,
    COUNT(DISTINCT order_id) AS order_count
FROM Sales
GROUP BY customer
HAVING COUNT(DISTINCT order_id) > 1
ORDER BY customer;


-- 6. AVERAGE BASKET ORDER VALUE

SELECT
    AVG(order_total) AS average_basket_value
FROM
(
    SELECT
        order_id,
        SUM(price * quantity) AS order_total
    FROM Sales
    GROUP BY order_id
) AS OrderTotals;


-- 7. REGION AND CITY SALES

SELECT
    region,
    city,
    SUM(price * quantity) AS total_revenue
FROM Sales
GROUP BY region, city
ORDER BY region, city;


-- 8. TOTAL SALES AND ORDER COUNT

SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(price * quantity) AS total_revenue
FROM Sales;


