
-- =====================================================
-- RETAIL SALES MANAGEMENT AND ANALYTICS SYSTEM
-- DATABASE NAME: retail_sales_db
-- =====================================================


-- 1. CREATE DATABASE

CREATE DATABASE retail_sales_db;

USE retail_sales_db;


-- =====================================================
-- 2. CREATE ADMIN TABLE
-- =====================================================

CREATE TABLE admin (
    admin_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL
);


-- =====================================================
-- 3. CREATE PRODUCTS TABLE
-- =====================================================

CREATE TABLE products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(100),
    price DECIMAL(10,2) NOT NULL,
    stock_quantity INT DEFAULT 0
);


-- =====================================================
-- 4. CREATE SALES TABLE
-- =====================================================

CREATE TABLE sales (
    sale_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT,
    sale_date DATE NOT NULL,
    city VARCHAR(100),
    store VARCHAR(100),
    quantity INT NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    discount_percent DECIMAL(5,2) DEFAULT 0,
    total_sales DECIMAL(12,2) NOT NULL,
    payment_mode VARCHAR(50),
    customer_type VARCHAR(50),

    FOREIGN KEY (product_id)
    REFERENCES products(product_id)
);


-- =====================================================
-- 5. SHOW DATABASE TABLES
-- =====================================================

USE retail_sales_db;

SHOW TABLES;


-- =====================================================
-- 6. ADD UNIQUE CONSTRAINT TO PRODUCTS
-- =====================================================

ALTER TABLE products
ADD UNIQUE (product_name);


-- =====================================================
-- 7. VIEW ALL PRODUCTS
-- =====================================================

USE retail_sales_db;

SELECT * FROM products;


-- =====================================================
-- 8. CHECK SALES TABLE STRUCTURE
-- =====================================================

USE retail_sales_db;

DESCRIBE sales;


-- =====================================================
-- 9. ADD SOURCE_KEY COLUMN TO SALES
-- =====================================================

ALTER TABLE sales
ADD COLUMN source_key VARCHAR(64) UNIQUE;


-- =====================================================
-- 10. COUNT TOTAL SALES RECORDS
-- =====================================================

USE retail_sales_db;

SELECT COUNT(*) AS Total_Sales_Records
FROM sales;


-- =====================================================
-- 11. DISPLAY SALES WITH PRODUCT NAMES
-- =====================================================

SELECT
    s.sale_id,
    p.product_name,
    s.sale_date,
    s.city,
    s.quantity,
    s.unit_price,
    s.total_sales
FROM sales s
LEFT JOIN products p
ON s.product_id = p.product_id
LIMIT 10;


-- =====================================================
-- 12. COUNT TOTAL SALES
-- =====================================================

SELECT COUNT(*) AS Total_Sales
FROM sales;


-- =====================================================
-- 13. CHECK BREAD STOCK QUANTITY
-- =====================================================

SELECT
    product_name,
    stock_quantity
FROM products
WHERE product_name = 'Bread';


-- =====================================================
-- 14. VIEW ALL PRODUCT DETAILS
-- =====================================================

SELECT
    product_id,
    product_name,
    category,
    price,
    stock_quantity
FROM products;


-- =====================================================
-- 15. VIEW ALL SALES DETAILS
-- =====================================================

SELECT * FROM sales;

-- =====================================================
-- 16. VIEW ALL PRODUCTS DETAILS
-- =====================================================

SELECT * FROM products;

-- =====================================================
-- 17. COUNT TOTAL PRODUCTS
-- =====================================================

SELECT COUNT(*) AS Total_Products
FROM products;