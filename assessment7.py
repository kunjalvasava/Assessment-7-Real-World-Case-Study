import sqlite3

# Connect to a database
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

# Tables
cursor.execute("CREATE TABLE customers (customer_id INT, name TEXT, city TEXT)")
cursor.execute("CREATE TABLE orders (order_id INT, customer_id INT, order_date DATE, amount REAL)")
cursor.execute("CREATE TABLE products (product_id INT, product_name TEXT, price REAL)")
cursor.execute("CREATE TABLE order_items (order_id INT, product_id INT, quantity INT)")

# Sample Data
cursor.executemany("INSERT INTO customers VALUES (?,?,?)", [(1, 'Amit', 'Mumbai'), (2, 'Neha', 'Delhi'), (3, 'Raj', 'Mumbai'), (4, 'Sita', 'Bangalore')])
cursor.executemany("INSERT INTO orders VALUES (?,?,?,?)", [(101, 1, '2023-01-15', 30000), (102, 1, '2023-02-10', 25000), (103, 2, '2023-02-20', 15000)])
cursor.executemany("INSERT INTO products VALUES (?,?,?)", [(501, 'Laptop', 50000), (502, 'Phone', 20000)])
cursor.executemany("INSERT INTO order_items VALUES (?,?,?)", [(101, 501, 1), (102, 502, 2), (103, 502, 1)])

# 1: Total orders per customer
print("\n1. Total orders per customer:")
cursor.execute("""
    SELECT c.name, COUNT(o.order_id) 
    FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id 
    GROUP BY c.name
""")
print(cursor.fetchall())

# 2: Customers who never placed an order
print("\n2. Customers who never placed an order:")
cursor.execute("""
    SELECT name FROM customers 
    WHERE customer_id NOT IN (SELECT customer_id FROM orders)
""")
print(cursor.fetchall())

# 3: Highest selling product
print("\n3. Highest selling product (by quantity):")
cursor.execute("""
    SELECT p.product_name, SUM(oi.quantity) as total_qty 
    FROM products p JOIN order_items oi ON p.product_id = oi.product_id 
    GROUP BY p.product_name ORDER BY total_qty DESC LIMIT 1
""")
print(cursor.fetchall())

# 4: Monthly sales report
print("\n4. Monthly sales report:")
cursor.execute("""
    SELECT strftime('%Y-%m', order_date) as month, SUM(amount) 
    FROM orders GROUP BY month
""")
print(cursor.fetchall())

# 5: Customers with total purchase > ₹50,000
print("\n5. Customers with total purchase > 50,000:")
cursor.execute("""
    SELECT c.name, SUM(o.amount) as total 
    FROM customers c JOIN orders o ON c.customer_id = o.customer_id 
    GROUP BY c.name HAVING total > 50000
""")
print(cursor.fetchall())

# 6: Top 3 cities by revenue
print("\n6. Top 3 cities by revenue:")
cursor.execute("""
    SELECT c.city, SUM(o.amount) as revenue 
    FROM customers c JOIN orders o ON c.customer_id = o.customer_id 
    GROUP BY c.city ORDER BY revenue DESC LIMIT 3
""")
print(cursor.fetchall())

conn.close()