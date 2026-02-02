import streamlit as st

def login_user():
    st.subheader("🔐 Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "admin":
            st.success("✅ Logged in as Admin")
        else:
            st.error("❌ Invalid credentials")
