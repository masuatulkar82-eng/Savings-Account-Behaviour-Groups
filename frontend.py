import streamlit as st
import matplotlib.pyplot as plt

from model_backend import train_model, analyze_account, get_pca_data

st.set_page_config(
    page_title="Savings Account Analyzer",
    page_icon="🏦",
    layout="wide"
)

@st.cache_resource
def load_model():
    return train_model()

scaler, model, group_names, threshold = load_model()

points, groups, unusual = get_pca_data(scaler, model, threshold)

st.title("Savings Account Behaviour Analyzer")
st.write(
    "Analyze customer account behaviour and identify unusual patterns."
)

st.divider()

st.subheader("Project Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Accounts", len(groups))

with col2:
    st.metric("Customer Groups", 3)

with col3:
    st.metric("Unusual Accounts", int(unusual.sum()))

with col4:
    st.metric("Analysis Type", "Unsupervised")

st.divider()

st.subheader("Customer Account Details")
st.caption("Enter the account usage details below.")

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

    st.subheader("Customer Groups (PCA Plot)")

    fig, ax = plt.subplots(figsize=(8, 5))

    for c in sorted(set(groups)):
        mask = (groups == c) & (~unusual)
        ax.scatter(
            points[mask, 0],
            points[mask, 1],
            s=20,
            alpha=0.6,
            label=group_names[c]
        )

    ax.scatter(
        points[unusual, 0],
        points[unusual, 1],
        s=90,
        facecolors="none",
        edgecolors="red",
        linewidths=1.8,
        label="Unusual"
    )

    ax.set_xlabel("PC1")
    ax.set_ylabel("PC2")
    ax.legend()
    st.pyplot(fig)
    st.caption(
        "PCA reduces the 5 features to 2 so the groups can be seen on one chart. "
        "Red circles are accounts far from their group."
    )
    st.divider()
    st.caption(
        "Note: This project uses simulated data. "
        "Unusual means different from identified groups, "
        "not suspicious or fraudulent."
    )
