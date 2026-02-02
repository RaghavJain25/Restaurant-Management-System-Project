import streamlit as st
from streamlit_option_menu import option_menu
from order import take_order
from menu import manage_menu
from report import sales_report

# ------------------ Page Config ------------------
st.set_page_config(
    page_title="🍽️ Restaurant Manager",
    layout="wide",
    page_icon="🍴"
)

# ------------------ CSS Styling ------------------
st.markdown("""
    <style>
    /* Background */
    .stApp {
        background-image: url('https://images.unsplash.com/photo-1504674900247-0877df9cc836');
        background-size: cover;
        background-attachment: fixed;
    }

    /* Block container padding */
    .block-container {
        padding-top: 3rem;
        padding-bottom: 3rem;
        padding-left: 3rem;
        padding-right: 3rem;
        background-color: rgba(255, 255, 255, 0.9);
        border-radius: 15px;
    }

    /* Title styling */
    .main-title {
        font-size: 3rem;
        font-weight: 800;
        color: #FF4B4B;
        text-align: center;
        margin-bottom: 0.5rem;
    }

    .sub-header {
        font-size: 1.2rem;
        color: #444;
        text-align: center;
        margin-bottom: 2rem;
    }

    /* Card section */
    .menu-box {
        background-color: #ffffff;
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        margin-bottom: 2rem;
    }

    .menu-title {
        font-size: 1.6rem;
        font-weight: bold;
        color: #FF4B4B;
        margin-bottom: 1rem;
    }

    /* Sidebar logo */
    .sidebar-logo {
        display: flex;
        justify-content: center;
        margin-bottom: 20px;
    }

    .sidebar-logo img {
        border-radius: 100%;
        width: 100px;
        height: 100px;
    }
    </style>
""", unsafe_allow_html=True)

# ------------------ Sidebar ------------------
with st.sidebar:
    st.markdown("<div class='sidebar-logo'><img src='https://cdn-icons-png.flaticon.com/512/135/135620.png'></div>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: white;'>🍴 Restaurant Manager</h3>", unsafe_allow_html=True)

    choice = option_menu(
        menu_title="",
        options=["Take Order", "Manage Menu", "Sales Report"],  # Removed "Login" from here
        icons=["cart", "list-ul", "bar-chart-line"],
        default_index=0,
        styles={
            "container": {"padding": "5px", "background-color": "#343a40"},
            "icon": {"color": "white", "font-size": "18px"},
            "nav-link": {
                "color": "white",
                "font-size": "16px",
                "text-align": "left",
                "margin": "0px",
                "padding": "10px 15px",
                "border-radius": "10px"
            },
            "nav-link-selected": {"background-color": "#FF4B4B"},
        }
    )
# ------------------ Header ------------------
st.markdown("<div class='main-title'>Restaurant Manager Dashboard</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-header'>💼 Manage orders, menu, and sales reports from one place</div>", unsafe_allow_html=True)

# ------------------ Main Section ------------------ 
if choice == "Take Order":
    st.markdown("<div class='menu-box'>", unsafe_allow_html=True)
    st.markdown("<div class='menu-title'>🧾 Take a New Order</div>", unsafe_allow_html=True)
    take_order()
    st.markdown("</div>", unsafe_allow_html=True)

elif choice == "Manage Menu":
    st.markdown("<div class='menu-box'>", unsafe_allow_html=True)
    st.markdown("<div class='menu-title'>📋 Manage Your Restaurant Menu</div>", unsafe_allow_html=True)
    manage_menu()
    st.markdown("</div>", unsafe_allow_html=True)

elif choice == "Sales Report":
    st.markdown("<div class='menu-box'>", unsafe_allow_html=True)
    st.markdown("<div class='menu-title'>📊 Sales Report Overview</div>", unsafe_allow_html=True)
    sales_report()
    st.markdown("</div>", unsafe_allow_html=True)
