import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Insurance Dashboard",
    layout="wide"
)

st.title("📊 Insurance Data Dashboard")

# -----------------------------
# Database Connection
# -----------------------------
engine = create_engine("mysql+pymysql://akash:akash123@localhost/Phonepe_Analysis")

# -----------------------------
# Load Data
# -----------------------------
query = "SELECT * FROM aggregated_insurance"
df = pd.read_sql(query, con=engine)

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.header("🔍 Filters")

# Year Dropdown
years = sorted(df["year"].dropna().unique())
selected_year = st.sidebar.selectbox("Select Year", years)

# State Dropdown
states = sorted(df["state"].dropna().unique())
selected_state = st.sidebar.selectbox("Select State", states)

# Transaction Type Dropdown
txn_types = sorted(df["category"].dropna().unique())
selected_txn = st.sidebar.selectbox("Select Transaction Type", txn_types)

# -----------------------------
# Apply Filters
# -----------------------------
filtered_df = df[
    (df["year"] == selected_year) &
    (df["state"] == selected_state) &
    (df["category"] == selected_txn)
]

# -----------------------------
# Show Data
# -----------------------------
st.subheader("Filtered Data")
st.dataframe(filtered_df)


