import streamlit as st

st.set_page_config(
    page_title="Savings Account Analyzer",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Savings Account Behaviour Analyzer")
st.write("Analyze customer account behaviour and identify unusual patterns.")

st.divider()

# Dashboard
st.subheader("📊 Project Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Accounts", "500")
col2.metric("Customer Groups", "3")
col3.metric("Analysis Type", "Unsupervised")

st.divider()

# Customer Input
st.subheader("👤 Customer Account Details")
st.write("Enter the account usage details below.")

c1, c2 = st.columns(2)

with c1:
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

with c2:
    upi_transactions = st.number_input(
        "UPI Transactions",
        min_value=0,
        max_value=100,
        value=10
    )

    atm_visits = st.number_input(
        "ATM Visits",
        min_value=0,
        max_value=15,
        value=2
    )

st.divider()

if st.button("🔍 Analyze Account", use_container_width=True):
    st.info("Backend and Machine Learning model will be connected here.")

st.divider()

# Result Section
st.subheader("📋 Analysis Result")

col1, col2 = st.columns(2)

with col1:
    st.write("**Customer Group**")
    st.info("Waiting for analysis...")

with col2:
    st.write("**Account Status**")
    st.warning("Waiting for analysis...")

st.caption(
    "Note: This project uses simulated data. "
    "Unusual means different from the identified groups, "
    "not suspicious or fraudulent."
)
