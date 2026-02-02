import streamlit as st
from db import get_connection
import pandas as pd

# ------------------ CSS Styling ------------------
st.markdown("""
    <style>
    /* Form styling */
    .form-container {
        background-color: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0px 0px 10px rgba(0, 0, 0, 0.1);
    }

    /* Button styling */
    .stButton>button {
        background-color: #FF4B4B;
        color: white;
        font-weight: bold;
        border-radius: 10px;
        padding: 10px 20px;
        border: none;
        transition: background-color 0.3s ease;
    }

    .stButton>button:hover {
        background-color: #FF2A2A;
    }

    /* Dataframe styling */
    .stDataFrame {
        background-color: #f9f9f9;
        padding: 10px;
        border-radius: 10px;
        box-shadow: 0px 0px 10px rgba(0, 0, 0, 0.1);
    }

    /* Header styling */
    .main-header {
        font-size: 2rem;
        font-weight: bold;
        color: #FF4B4B;
        margin-bottom: 20px;
    }

    .sub-header {
        font-size: 1.1rem;
        color: #444;
    }
    </style>
""", unsafe_allow_html=True)


def manage_menu():
    st.markdown("<div class='main-header'>🍔 Menu Management</div>", unsafe_allow_html=True)

    # Create form container for adding items
    with st.container():
        st.markdown("<div class='form-container'>", unsafe_allow_html=True)
        st.write("### Add New Menu Item")

        # Input fields for new menu item
        col1, col2 = st.columns([3, 2])
        with col1:
            name = st.text_input("Item Name", placeholder="e.g., Cheeseburger")
            category = st.text_input("Category", placeholder="e.g., Burgers")
        with col2:
            price = st.number_input("Price", min_value=0.0, step=0.5, format="%.2f", placeholder="e.g., 12.99")

        # Add Item Button
        if st.button("Add Item"):
            if name and category and price:
                try:
                    conn = get_connection()
                    if conn:
                        cursor = conn.cursor()
                        cursor.execute("INSERT INTO menu_items (name, category, price) VALUES (%s, %s, %s)",
                                       (name, category, price))
                        conn.commit()
                        cursor.close()
                        conn.close()
                        st.success(f"Item '{name}' added to the menu!")
                    else:
                        st.error("Failed to connect to the database.")
                except Exception as e:
                    st.error(f"An error occurred: {e}")
            else:
                st.error("Please fill in all fields.")

        st.markdown("</div>", unsafe_allow_html=True)

    # Displaying the current menu in a styled table
    st.write("### Current Menu")

    try:
        conn = get_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM menu_items")
            menu_items = cursor.fetchall()
            conn.close()

            if menu_items:
                df = pd.DataFrame(menu_items)

                # Styling the dataframe
                st.markdown("<div class='stDataFrame'>", unsafe_allow_html=True)
                st.dataframe(df, use_container_width=True)
                st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.warning("No items found in the menu.")
        else:
            st.error("Failed to connect to the database.")
    except Exception as e:
        st.error(f"An error occurred while fetching the menu items: {e}")
