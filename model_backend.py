import pandas as pd
import numpy as np

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

FEATURES = [
    "avg_balance",
    "monthly_deposits",
    "monthly_withdrawals",
    "upi_transactions",
    "atm_visits"
]


def train_model():

    df = pd.read_csv("project6b_customer_groups.csv")

    X = df[FEATURES]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    )

    df["cluster"] = model.fit_predict(X_scaled)

    profiles = df.groupby("cluster")[FEATURES].mean()

    daily_cluster = profiles["upi_transactions"].idxmax()

    remaining = [
        c for c in profiles.index if c != daily_cluster
    ]

    cash_cluster = profiles.loc[
        remaining, "atm_visits"
    ].idxmax()

    salaried_cluster = [
        c for c in remaining if c != cash_cluster
    ][0]

    group_names = {
        salaried_cluster: "Salaried Savers",
        daily_cluster: "Daily-Spend Users",
        cash_cluster: "Cash-Heavy Users"
    }

    distances = np.linalg.norm(
        X_scaled - model.cluster_centers_[df["cluster"]],
        axis=1
    )

    threshold = np.percentile(distances, 98)

    return scaler, model, group_names, threshold


def analyze_account(values, scaler, model, group_names, threshold):

    account = pd.DataFrame([values], columns=FEATURES)

    scaled_account = scaler.transform(account)

    cluster = model.predict(scaled_account)[0]

    distance = np.linalg.norm(
        scaled_account - model.cluster_centers_[cluster]
    )

    group = group_names[cluster]

    if distance > threshold:
        status = "Unusual, Review Manually"
    else:
        status = "Looks Usual"

    return group, status


def get_pca_data(scaler, model, threshold):

    df = pd.read_csv("project6b_customer_groups.csv")

    X_scaled = scaler.transform(df[FEATURES])

    pca = PCA(n_components=2)
    points = pca.fit_transform(X_scaled)

    groups = model.predict(X_scaled)

    distances = np.linalg.norm(
        X_scaled - model.cluster_centers_[groups],
        axis=1
    )
    unusual = distances > threshold

    return points, groups, unusual
