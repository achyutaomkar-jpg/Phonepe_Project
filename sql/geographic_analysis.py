# Importing required libraries
from sqlalchemy import create_engine  # Used to create a connection to the MySQL database
import pandas as pd  # Used for handling and analyzing tabular data
import streamlit as st  # Used to build interactive web dashboards
import plotly.express as px  # Used for creating interactive visualizations

# Creating a connection to the MySQL database
engine = create_engine("mysql+pymysql://akash:akash123@localhost/Phonepe_Analysis")


# -----------------------------
# Load Data
# -----------------------------

# Function to fetch geographical data from the database
def load_geographical_data():

    # Query to get total transaction amount per state
    query_1 = """
    SELECT state, SUM(transaction_amount) AS total_amount
    FROM map_transaction
    GROUP BY state
    ORDER BY total_amount DESC;
    """
    
    # Executing query and loading data into DataFrame
    df_statewise_transaction = pd.read_sql(query_1, con=engine).fillna(0)

    # Query to get total insurance amount per state
    query_2 = """
    SELECT state, SUM(transaction_amount) AS total_insurance
    FROM map_insurance
    GROUP BY state
    ORDER BY total_insurance DESC;
    """
    
    df_statewise_insurance = pd.read_sql(query_2, con=engine).fillna(0)

    # Query to get total transaction amount per district
    query_3 = """
    SELECT district, SUM(transaction_amount) AS total_transaction
    FROM map_transaction
    GROUP BY district
    ORDER BY total_transaction DESC;
    """
    
    df_districtwise_transaction = pd.read_sql(query_3, con=engine).fillna(0)

    # Query to get total insurance amount per district
    query_4 = """
    SELECT district, SUM(transaction_amount) AS total_insurance
    FROM map_insurance
    GROUP BY district
    ORDER BY total_insurance DESC;
    """
    
    df_districtwise_insurance = pd.read_sql(query_4, con=engine).fillna(0)

    # Returning all DataFrames
    return df_statewise_transaction, df_statewise_insurance, df_districtwise_transaction, df_districtwise_insurance


# Calling the function and storing results in variables
df_statewise_transaction, df_statewise_insurance, df_districtwise_transaction, df_districtwise_insurance = load_geographical_data()


# -----------------------------
# Title
# -----------------------------

# Setting the dashboard title
st.title("🌍 Geographical Analysis Dashboard")


# -----------------------------
# Sorting Data
# -----------------------------

# Sorting state-wise transaction data in descending order
df_state_txn = df_statewise_transaction.sort_values("total_amount", ascending=False).reset_index(drop=True)

# Sorting state-wise insurance data
df_state_ins = df_statewise_insurance.sort_values("total_insurance", ascending=False).reset_index(drop=True)

# Sorting district-wise transaction data
df_dist_txn = df_districtwise_transaction.sort_values("total_transaction", ascending=False).reset_index(drop=True)

# Sorting district-wise insurance data
df_dist_ins = df_districtwise_insurance.sort_values("total_insurance", ascending=False).reset_index(drop=True)


# -----------------------------
# Plot 1
# -----------------------------

# Subheading for first visualization
st.subheader("📊 Transactions per State")

# Check if data is available
if df_state_txn.empty:
    st.warning("No data available")
else:
    # Creating horizontal bar chart
    fig = px.bar(
        df_state_txn,
        x="total_amount",
        y="state",
        orientation='h',
        height=18 * len(df_state_txn)  # Dynamic height based on number of states
    )

    # Display chart
    st.plotly_chart(fig, use_container_width=True)

    # Extract top 3 and bottom 3 states
    top_states = df_state_txn.head(3)["state"].tolist()
    bottom_states = df_state_txn.tail(3)["state"].tolist()

    # Display insights
    st.markdown(f"""
📌 **Insight:**  
Top performing states are **{", ".join(top_states)}**.  
Lower performing states include **{", ".join(bottom_states)}**.
""")

    # Display recommendations
    st.success(f"""
💡 **Recommendation:**  
• Focus premium services in **{", ".join(top_states)}**  
• Increase awareness campaigns in **{", ".join(bottom_states)}**  
""")

# Divider for UI separation
st.divider()


# -----------------------------
# Plot 2
# -----------------------------

# Subheading
st.subheader("🛡️ Insurance per State")

# Check for empty data
if df_state_ins.empty:
    st.warning("No data available")
else:
    # Create bar chart
    fig = px.bar(
        df_state_ins,
        x="total_insurance",
        y="state",
        orientation='h',
        height=18 * len(df_state_txn)
    )

    st.plotly_chart(fig, use_container_width=True)

    # Extract top and bottom states
    top_states = df_state_ins.head(3)["state"].tolist()
    bottom_states = df_state_ins.tail(3)["state"].tolist()

    # Insights
    st.markdown(f"""
📌 **Insight:**  
Insurance adoption is highest in **{", ".join(top_states)}**.  
Lower adoption seen in **{", ".join(bottom_states)}**.
""")

    # Recommendations
    st.success(f"""
💡 **Recommendation:**  
• Launch advanced insurance products in **{", ".join(top_states)}**  
• Promote awareness and onboarding in **{", ".join(bottom_states)}**  
""")

st.divider()


# -----------------------------
# Plot 3
# -----------------------------

# Subheading
st.subheader("📍 Transactions per District")

# Check for empty data
if df_dist_txn.empty:
    st.warning("No data available")
else:
    # Create bar chart
    fig = px.bar(
        df_dist_txn,
        x="total_transaction",
        y="district",
        orientation='h',
        height=18 * len(df_state_txn)
    )

    st.plotly_chart(fig, use_container_width=True)

    # Extract top and bottom districts
    top_districts = df_dist_txn.head(3)["district"].tolist()
    bottom_districts = df_dist_txn.tail(3)["district"].tolist()

    # Insights
    st.markdown(f"""
📌 **Insight:**  
Top districts are **{", ".join(top_districts)}**.  
Lower activity districts include **{", ".join(bottom_districts)}**.
""")

    # Recommendations
    st.success(f"""
💡 **Recommendation:**  
• Strengthen infrastructure in **{", ".join(top_districts)}**  
• Expand digital reach in **{", ".join(bottom_districts)}**  
""")

st.divider()


# -----------------------------
# Plot 4
# -----------------------------

# Subheading
st.subheader("🏥 Insurance per District")

# Check for empty data
if df_dist_ins.empty:
    st.warning("No data available")
else:
    # Create bar chart
    fig = px.bar(
        df_dist_ins,
        x="total_insurance",
        y="district",
        orientation='h',
        height=18 * len(df_state_txn)
    )

    st.plotly_chart(fig, use_container_width=True)

    # Extract top and bottom districts
    top_districts = df_dist_ins.head(3)["district"].tolist()
    bottom_districts = df_dist_ins.tail(3)["district"].tolist()

    # Insights
    st.markdown(f"""
📌 **Insight:**  
Insurance usage is highest in **{", ".join(top_districts)}**.  
Lowest in **{", ".join(bottom_districts)}**.
""")

    # Recommendations
    st.success(f"""
💡 **Recommendation:**  
• Introduce premium insurance plans in **{", ".join(top_districts)}**  
• Run targeted campaigns in **{", ".join(bottom_districts)}**  
""")

# Final divider
st.divider()