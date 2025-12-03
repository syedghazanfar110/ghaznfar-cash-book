import streamlit as st
import pandas as pd
from datetime import datetime
import os
import database as db

# --- App Configuration ---
st.set_page_config(
    page_title="Ghazanfar Cash Book",
    page_icon="💰",
    layout="wide"
)

# --- App Title ---
st.title("💰 Ghazanfar Cash Book")
st.markdown("A simple and effective way to manage your finances.")

# --- Helper Functions ---
def format_currency(amount):
    """Formats the amount as PKR currency."""
    return f"PKR {amount:,.2f}"

# --- Sidebar for New Transaction ---
st.sidebar.header("Add New Transaction")
with st.sidebar.form("transaction_form", clear_on_submit=True):
    trans_date = st.date_input("Date", datetime.now())
    trans_description = st.text_input("Description")
    trans_type = st.selectbox("Type", ["Received", "Payment"])
    trans_amount = st.number_input("Amount", min_value=0.01, format="%.2f")
    
    submitted = st.form_submit_button("Add Transaction")
    if submitted:
        if not trans_description:
            st.sidebar.error("Please enter a description.")
        else:
            db.add_transaction(trans_date.strftime("%Y-%m-%d"), trans_description, trans_type, trans_amount)
            st.sidebar.success("Transaction added successfully!")

# --- Main Dashboard ---

# 1. Financial Summary
st.header("Dashboard")
total_income, total_expenses, balance = db.get_financial_summary()

col1, col2, col3 = st.columns(3)
col1.metric("Total Income", format_currency(total_income))
col2.metric("Total Expenses", format_currency(total_expenses))
col3.metric("Current Balance", format_currency(balance))

st.markdown("---")

# 2. Transactions Table
st.header("All Transactions")
transactions_df = db.get_transactions()

if transactions_df.empty:
    st.info("No transactions found. Add a new transaction using the form on the left.")
else:
    # Format the amount column for display
    transactions_df_display = transactions_df.copy()
    transactions_df_display['amount'] = transactions_df_display['amount'].apply(format_currency)
    
    st.dataframe(transactions_df_display, use_container_width=True)

