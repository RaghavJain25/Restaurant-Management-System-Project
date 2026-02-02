import streamlit as st
from db import get_connection
import pandas as pd

def take_order():

    customer_name = st.text_input("Customer Name")
    phone = st.text_input("Phone")

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM menu_items")
    menu = cursor.fetchall()
    menu_df = pd.DataFrame(menu)

    order_items = []
    for index, row in menu_df.iterrows():
        qty = st.number_input(f"{row['name']} (₹{row['price']})", min_value=0, key=row['item_id'])
        if qty > 0:
            order_items.append((row['item_id'], qty, row['price']))

    if st.button("Place Order"):
        # Add customer
        cursor.execute("INSERT INTO customers (name, phone) VALUES (%s, %s)", (customer_name, phone))
        customer_id = cursor.lastrowid

        total = sum([qty * price for _, qty, price in order_items])

        # Create order
        cursor.execute("INSERT INTO orders (customer_id, total) VALUES (%s, %s)", (customer_id, total))
        order_id = cursor.lastrowid

        for item_id, qty, _ in order_items:
            cursor.execute("INSERT INTO order_items (order_id, item_id, quantity) VALUES (%s, %s, %s)", (order_id, item_id, qty))

        conn.commit()
        st.success(f"Order Placed Successfully! Total Bill: ₹{total}")

    cursor.close()
    conn.close()
