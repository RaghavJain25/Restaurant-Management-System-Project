import streamlit as st
from db import get_connection
import pandas as pd

def sales_report():
    st.subheader("📈 Sales Report")

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT o.order_id, c.name AS customer, o.order_date, o.total
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        ORDER BY o.order_date DESC
    """)

    data = cursor.fetchall()
    df = pd.DataFrame(data)
    st.dataframe(df)

    st.write("### Total Sales: ₹", df['total'].sum() if not df.empty else 0)

    cursor.close()
    conn.close()
