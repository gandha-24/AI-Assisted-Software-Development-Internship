-- 6 made-up customers (two in Chennai; customer 5 has NULL email; customer 6 has 0 orders)
INSERT INTO customers (id, name, email, city, joined_date) VALUES
(1, 'Customer A', 'a@example.com', 'Chennai', '2026-01-10'),
(2, 'Customer B', 'b@example.com', 'Bengaluru', '2026-02-05'),
(3, 'Customer C', 'c@example.com', 'Chennai', '2026-02-18'),
(4, 'Customer D', 'd@example.com', 'Pune', '2026-03-01'),
(5, 'Customer E', NULL, 'Hyderabad', '2026-03-12'),
(6, 'Customer F', 'f@example.com', 'Kochi', '2026-04-01');

-- 3 categories
INSERT INTO categories (id, name) VALUES
(1, 'Electronics'),
(2, 'Stationery'),
(3, 'Accessories');

-- 8 products (product 8 'Desk Lamp Pro' is never ordered)
INSERT INTO products (id, name, category_id, price) VALUES
(1, 'USB-C Hub', 1, 45.00),
(2, 'Wireless Mouse', 1, 30.00),
(3, 'Mechanical Keyboard', 1, 90.00),
(4, 'Grid Notebook', 2, 12.00),
(5, 'Fountain Pen', 2, 25.00),
(6, 'Laptop Sleeve', 3, 28.00),
(7, 'Cable Organizer', 3, 15.00),
(8, 'Desk Lamp Pro', 3, 60.00);

-- 12 orders (includes cancelled orders and NULL notes)
INSERT INTO orders (id, customer_id, order_date, status, notes) VALUES
(1, 1, '2026-05-01', 'completed', 'Leave at gate'),
(2, 1, '2026-05-10', 'completed', NULL),
(3, 2, '2026-05-12', 'completed', 'Gift wrap'),
(4, 2, '2026-05-15', 'cancelled', 'Customer changed mind'),
(5, 3, '2026-05-18', 'completed', NULL),
(6, 3, '2026-05-20', 'pending', NULL),
(7, 4, '2026-05-22', 'completed', 'Call on arrival'),
(8, 5, '2026-05-25', 'completed', NULL),
(9, 1, '2026-06-01', 'completed', NULL),
(10, 4, '2026-06-03', 'cancelled', 'Duplicate order'),
(11, 2, '2026-06-05', 'completed', NULL),
(12, 3, '2026-06-08', 'completed', 'Morning delivery');

-- Order items across the 12 orders
INSERT INTO order_items (id, order_id, product_id, quantity, unit_price) VALUES
(1, 1, 3, 1, 90.00),
(2, 1, 4, 2, 12.00),
(3, 2, 1, 2, 45.00),
(4, 3, 2, 2, 30.00),
(5, 3, 6, 1, 28.00),
(6, 4, 3, 2, 90.00),
(7, 5, 5, 2, 25.00),
(8, 6, 7, 3, 15.00),
(9, 7, 4, 5, 12.00),
(10, 8, 7, 2, 15.00),
(11, 9, 2, 1, 30.00),
(12, 10, 1, 1, 45.00),
(13, 11, 5, 1, 25.00),
(14, 12, 6, 2, 28.00);
