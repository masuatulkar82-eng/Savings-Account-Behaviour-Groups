
import streamlit as st

from backend import train_model, analyze_account

st.set_page_config(
    page_title="Savings Account Behaviour Groups",
    page_icon="🏦",
    layout="centered"
)

st.title("🏦 Savings Account Behaviour Groups")
st.write("Analyse customer account behaviour using Machine Learning.")

# Load trained model
@st.cache_resource
def load_model():
    return train_model()

scaler, model, group_names, threshold = load_model()

st.subheader("Customer Account Details")

avg_balance = st.number_input(
    "Average Balance (₹)",
    min_value=1000.0,
    max_value=500000.0,
    value=50000.0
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
    value=10
)

upi_transactions = st.number_input(
    "UPI Transactions",
    min_value=0,
    max_value=100,
    value=30
)

atm_visits = st.number_input(
    "ATM Visits",
    min_value=0,
    max_value=15,
    value=3
)

if st.button("Analyse Account"):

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

    st.subheader("Analysis Result")

    st.success(f"Customer Group: {group}")

    if status == "Looks Usual":
        st.success(f"Account Status: {status}")
    else:
        st.warning(f"Account Status: {status}")

