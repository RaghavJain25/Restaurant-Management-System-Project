# Resturant-Management-System-Project

🍽️ Restaurant Manager Dashboard (DBMS Project)

📌 Project Overview

The Restaurant Manager Dashboard is a Database Management System (DBMS)–based project designed to efficiently manage restaurant operations such as customer details, staff management, menu handling, order processing, and billing.
The system focuses on data integrity, automation, and structured database design using ER modeling, normalization, and PL/SQL triggers.
This project demonstrates real-world application of relational databases in the restaurant industry to reduce manual effort and improve operational efficiency. 

🎯 Problem Statement

Many restaurants still rely on manual or semi-automated systems, which lead to:

Data redundancy

Human errors

Delayed decision-making

This project aims to provide a centralized digital solution that enables restaurant managers to monitor customers, orders, menu items, staff, and billing efficiently using a well-designed DBMS. 

🛠️ Technologies Used

Database: Oracle / SQL

Language: SQL, PL/SQL

Concepts:

ER Modeling

Normalization (1NF, 2NF, 3NF)

Triggers

Foreign Key Constraints

🧩 System Features

Customer information management

Menu item management with pricing

Order processing and tracking

Automated billing system

Staff (Management) records

Secure authentication using passwords

Automated total price calculation using PL/SQL triggers

🗂️ Database Design

📊 Entities

Customer

Menu

Orders

Billing

Management

🔗 Relationships

One customer can place multiple orders

Each order is linked to menu items

Each order generates one bill

Management oversees operations

The database is fully normalized up to Third Normal Form (3NF) to ensure minimal redundancy and high data consistency. 

⚙️ PL/SQL Trigger

A trigger named trg_calculate_totalprice is used to:

Automatically calculate the total price of an order

Fetch item price from the Menu table

Multiply price by quantity before insert/update

This ensures accuracy and automation in billing. 


📄 Sample SQL Queries
-- View all customers
SELECT * FROM Customer;

-- View menu items
SELECT * FROM Menu;

-- View all orders
SELECT * FROM Orders;

-- View billing details
SELECT * FROM Billing;

-- Detailed order information
SELECT o.OrderID, c.Name, m.Item_name, oi.Quantity, oi.TotalPrice
FROM Orders o
JOIN Customer c ON o.Customer_id = c.Customer_id
JOIN Menu m ON o.Dish_id = m.Item_id;

✅ Conclusion

The Restaurant Manager Dashboard successfully integrates all core restaurant operations into a structured and efficient DBMS.
It improves accuracy, scalability, and management oversight while serving as a strong academic demonstration of database design principles and PL/SQL automation. 

