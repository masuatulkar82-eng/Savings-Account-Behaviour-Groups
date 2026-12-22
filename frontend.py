
import streamlit as st

from backend import train_model, analyze_account

# Page configuration
st.set_page_config(
    page_title="Savings Account Analyzer",
    page_icon="🏦",
    layout="wide"
)

# Load Machine Learning model
@st.cache_resource
def load_model():
    return train_model()

scaler, model, group_names, threshold = load_model()

# Header
st.title("🏦 Savings Account Behaviour Analyzer")
st.write(
    "Analyze customer account behaviour and identify unusual patterns."
)

st.divider()

# Project Overview
st.subheader("📊 Project Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Accounts", "500")

with col2:
    st.metric("Customer Groups", "3")

with col3:
    st.metric("Analysis Type", "Unsupervised")

st.divider()

# Customer Account Details
st.subheader("👤 Customer Account Details")
st.caption("Enter the account usage details below.")

# Input fields
col1, col2 = st.columns(2)

with col1:
    avg_balance = st.number_input(
        "Average Balance (₹)",
        min_value=1000,
        max_value=500000,
        value=10000
    )

    monthly_deposits = st.number_input(
        "Monthly Deposits",
        min_value=0,
        max_value=30,
        value=5
    )

    monthly_withdrawals = st.number_input(
        "Monthly Withdrawals",
        min_value=0,
        max_value=40,
        value=5
    )

with col2:
    upi_transactions = st.number_input(
        "UPI Transactions",
        min_value=0,
        max_value=100,
        value=20
    )

    atm_visits = st.number_input(
        "ATM Visits",
        min_value=0,
        max_value=15,
        value=2
    )

st.divider()

# Analyse button
if st.button("🔍 Analyse Account", use_container_width=True):

    values = [
        avg_balance,
        monthly_deposits,
        monthly_withdrawals,
        upi_transactions,
        atm_visits
    ]

    group, status = analyze_account(
        values,
        scaler,
        model,
        group_names,
        threshold
    )

    st.divider()

    # Analysis Result
    st.subheader("📋 Analysis Result")

    result1, result2 = st.columns(2)

    with result1:
        st.markdown("**Customer Group**")
        st.success(group)

    with result2:
        st.markdown("**Account Status**")

        if status == "Looks Usual":
            st.success(status)
        else:
            st.warning(status)

    st.divider()

    st.caption(
        "Note: This project uses simulated data. "
        "Unusual means different from identified groups, "
        "not suspicious or fraudulent."
    )
