-- ============================================================
-- saucedemo_test_queries.sql
-- SQL Queries for SauceDemo Test Data Validation
-- ============================================================
-- PURPOSE:
--   In a real project, these SQL queries would run against
--   the application's backend database to verify data integrity.
--   For SauceDemo (which has no real DB), these serve as:
--     1. Learning examples for writing test-related SQL
--     2. Templates to use in your own projects
--     3. Documentation of what data should exist
--
-- DATABASE: MySQL / PostgreSQL (syntax compatible with both)
-- ============================================================


-- ============================================================
-- SECTION 1: DATABASE SCHEMA (CREATE TABLE statements)
-- ============================================================
-- These tables represent what a real SauceDemo DB might look like

CREATE TABLE IF NOT EXISTS users (
    user_id       INT PRIMARY KEY AUTO_INCREMENT,
    username      VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    account_status ENUM('active', 'locked', 'problem', 'performance') DEFAULT 'active',
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS products (
    product_id    INT PRIMARY KEY AUTO_INCREMENT,
    name          VARCHAR(255) NOT NULL,
    description   TEXT,
    price         DECIMAL(10, 2) NOT NULL,
    image_url     VARCHAR(500),
    stock_qty     INT DEFAULT 100
);

CREATE TABLE IF NOT EXISTS orders (
    order_id      INT PRIMARY KEY AUTO_INCREMENT,
    user_id       INT NOT NULL,
    status        ENUM('pending', 'confirmed', 'shipped', 'cancelled') DEFAULT 'pending',
    total_amount  DECIMAL(10, 2),
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE TABLE IF NOT EXISTS order_items (
    item_id       INT PRIMARY KEY AUTO_INCREMENT,
    order_id      INT NOT NULL,
    product_id    INT NOT NULL,
    quantity      INT NOT NULL DEFAULT 1,
    unit_price    DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);


-- ============================================================
-- SECTION 2: SEED DATA (INSERT test data)
-- ============================================================

INSERT INTO users (username, password_hash, account_status) VALUES
('standard_user',           'hashed_secret_sauce', 'active'),
('locked_out_user',         'hashed_secret_sauce', 'locked'),
('problem_user',            'hashed_secret_sauce', 'problem'),
('performance_glitch_user', 'hashed_secret_sauce', 'performance');

INSERT INTO products (name, price, stock_qty) VALUES
('Sauce Labs Backpack',           29.99, 50),
('Sauce Labs Bike Light',          9.99, 100),
('Sauce Labs Bolt T-Shirt',       15.99, 75),
('Sauce Labs Fleece Jacket',      49.99, 30),
('Sauce Labs Onesie',              7.99, 200),
('Test.allTheThings() T-Shirt',   15.99, 60);

INSERT INTO orders (user_id, status, total_amount) VALUES
(1, 'confirmed', 39.98),   -- standard_user ordered 2 items
(1, 'pending',   29.99);   -- standard_user has another pending order

INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(1, 1, 1, 29.99),   -- Backpack
(1, 2, 1,  9.99),   -- Bike Light
(2, 4, 1, 49.99);   -- Fleece Jacket


-- ============================================================
-- SECTION 3: TEST VERIFICATION QUERIES
-- ============================================================
-- Run these after tests to verify the database is in correct state

-- ── TC-SQL-001: Verify all 4 test users exist ──────────────
SELECT
    username,
    account_status,
    CASE
        WHEN account_status = 'active'  THEN '✅ Should login OK'
        WHEN account_status = 'locked'  THEN '❌ Should be blocked'
        ELSE '⚠️ Special case'
    END AS expected_login_result
FROM users
ORDER BY user_id;

-- ── TC-SQL-002: Verify exactly 6 products exist ───────────
SELECT COUNT(*) AS product_count
FROM products;
-- Expected result: 6

-- ── TC-SQL-003: Verify no product has a NULL or zero price ─
SELECT product_id, name, price
FROM products
WHERE price IS NULL OR price <= 0;
-- Expected result: 0 rows (no invalid prices)

-- ── TC-SQL-004: Verify products sorted by price ascending ──
SELECT name, price
FROM products
ORDER BY price ASC;

-- ── TC-SQL-005: Verify products sorted by name A-Z ─────────
SELECT name, price
FROM products
ORDER BY name ASC;

-- ── TC-SQL-006: Check locked user cannot place orders ──────
SELECT u.username, u.account_status, COUNT(o.order_id) AS order_count
FROM users u
LEFT JOIN orders o ON u.user_id = o.user_id
WHERE u.account_status = 'locked'
GROUP BY u.user_id, u.username, u.account_status;
-- Expected: locked_out_user should have 0 orders

-- ── TC-SQL-007: Get all orders for standard_user ───────────
SELECT
    o.order_id,
    o.status,
    o.total_amount,
    o.created_at,
    COUNT(oi.item_id) AS item_count
FROM orders o
JOIN users u ON o.user_id = u.user_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE u.username = 'standard_user'
GROUP BY o.order_id, o.status, o.total_amount, o.created_at;

-- ── TC-SQL-008: Verify order total matches sum of items ─────
SELECT
    o.order_id,
    o.total_amount AS stored_total,
    SUM(oi.quantity * oi.unit_price) AS calculated_total,
    CASE
        WHEN o.total_amount = SUM(oi.quantity * oi.unit_price) THEN '✅ MATCH'
        ELSE '❌ MISMATCH'
    END AS validation
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY o.order_id, o.total_amount;

-- ── TC-SQL-009: Find out-of-stock products (edge case) ──────
SELECT name, stock_qty
FROM products
WHERE stock_qty = 0;
-- Expected: 0 rows for a healthy inventory

-- ── TC-SQL-010: Full order details report ──────────────────
SELECT
    u.username,
    o.order_id,
    o.status        AS order_status,
    p.name          AS product_name,
    oi.quantity,
    oi.unit_price,
    (oi.quantity * oi.unit_price) AS line_total
FROM users u
JOIN orders o      ON u.user_id   = o.user_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p    ON oi.product_id = p.product_id
ORDER BY u.username, o.order_id;


-- ============================================================
-- SECTION 4: CLEANUP QUERIES (run after tests if needed)
-- ============================================================

-- Delete test orders (run carefully — only in test environment!)
-- DELETE FROM order_items WHERE order_id IN (SELECT order_id FROM orders WHERE user_id = 1);
-- DELETE FROM orders WHERE user_id = 1;

-- Reset product stock to default
-- UPDATE products SET stock_qty = 100;
