# Import required libraries
from sqlalchemy import create_engine  # Used to create a connection with MySQL database
import pandas as pd  # Used for data manipulation and DataFrame operations
import streamlit as st  # Used for building interactive dashboards
import plotly.express as px  # Used for creating visualizations

# Establish database connection
engine = create_engine("mysql+pymysql://akash:akash123@localhost/Phonepe_Analysis")


# -----------------------------
# Load Data
# -----------------------------

# Function to fetch transaction-related data from database
def load_transaction_data():

    # Query to get total insurance policies and premium amount per year & quarter
    query_1 = """
    SELECT year, quarter,
           SUM(transaction_count) AS total_policies,
           SUM(transaction_amount) AS total_premium_amount
    FROM aggregated_insurance
    GROUP BY year, quarter
    ORDER BY year, quarter;
    """
    
    # Execute query and load into DataFrame
    df_total_insurance = pd.read_sql(query_1, con=engine).fillna(0)

    # Query to get total transactions and amount per year & quarter
    query_2 = """
    SELECT year, quarter,
           SUM(transaction_count) AS total_transactions,
           SUM(transaction_amount) AS total_amount
    FROM aggregated_transaction
    GROUP BY year, quarter
    ORDER BY year, quarter;
    """
    
    df_total_transactions = pd.read_sql(query_2, con=engine).fillna(0)

    # Query to get transaction distribution by category
    query_3 = """
    SELECT category,
           SUM(transaction_count) AS total_transactions,
           SUM(transaction_amount) AS total_amount
    FROM aggregated_transaction
    GROUP BY category
    ORDER BY total_amount DESC;
    """
    
    df_category_distribution = pd.read_sql(query_3, con=engine).fillna(0)

    # Query to calculate yearly growth using SQL window function (LAG)
    query_4 = """
    SELECT year,
           SUM(transaction_amount) AS total_amount,
           LAG(SUM(transaction_amount)) OVER (ORDER BY year) AS prev_year_amount
    FROM aggregated_transaction
    GROUP BY year
    ORDER BY year;
    """
    
    df_growth_rate = pd.read_sql(query_4, con=engine).fillna(0)

    # Return all DataFrames
    return df_total_insurance, df_total_transactions, df_category_distribution, df_growth_rate


# Calling function and storing results
df_total_insurance, df_total_transactions, df_category_distribution, df_growth_rate = load_transaction_data()


# -----------------------------
# Title
# -----------------------------

# Dashboard title
st.title("📊 Transaction Analysis Dashboard")


# -----------------------------
# Plot 1
# -----------------------------

# Subheading for insurance trends
st.subheader("📈 Insurance Trends Over Time")

# Create combined year-quarter column for better visualization
df_total_insurance["year_quarter"] = (
    df_total_insurance["year"].astype(str) + "-Q" +
    df_total_insurance["quarter"].astype(str)
)

# Check if data is available
if df_total_insurance.empty:
    st.warning("No insurance data available")
else:
    # Line chart for policies and premium amount
    fig = px.line(
        df_total_insurance,
        x="year_quarter",
        y=["total_policies", "total_premium_amount"],
        markers=True
    )
    st.plotly_chart(fig)

    # Calculate growth in premium amount
    growth = df_total_insurance["total_premium_amount"].iloc[-1] - df_total_insurance["total_premium_amount"].iloc[0]

    # Display insight
    st.markdown(f"""
📌 **Insight:**  
Insurance premium shows an overall {'increase' if growth > 0 else 'decline'} over time.
""")

    # Recommendation
    st.success("""
💡 **Recommendation:**  
• Continue expanding insurance offerings  
• Introduce high-value premium plans  
""")

st.divider()


# -----------------------------
# Plot 2
# -----------------------------

# Subheading
st.subheader("🧩 Transaction Distribution by Quarter")

# Group data by quarter to get total transactions
df_quarter = df_total_transactions.groupby("quarter")["total_transactions"].sum().reset_index()

# Check if data exists
if df_quarter.empty:
    st.warning("No transaction data available")
else:
    # Create pie chart
    fig = px.pie(
        df_quarter,
        names="quarter",
        values="total_transactions"
    )
    st.plotly_chart(fig)

    # Identify highest and lowest quarters
    max_q = df_quarter.loc[df_quarter["total_transactions"].idxmax(), "quarter"]
    min_q = df_quarter.loc[df_quarter["total_transactions"].idxmin(), "quarter"]

    # Display insight
    st.markdown(f"""
📌 **Insight:**  
Quarter **Q{max_q}** has highest transactions, while **Q{min_q}** has lowest.
""")

    # Recommendation
    st.success(f"""
💡 **Recommendation:**  
• Prepare infrastructure for **Q{max_q} peak load**  
• Boost campaigns during **Q{min_q} to increase activity**  
""")

st.divider()


# -----------------------------
# Plot 3
# -----------------------------

# Subheading
st.subheader("📊 Category Distribution")

# Check if data exists
if df_category_distribution.empty:
    st.warning("No category data available")
else:
    # Horizontal bar chart
    fig = px.bar(
        df_category_distribution,
        x="total_transactions",
        y="category",
        orientation='h',
        height=100 * len(df_category_distribution)  # Dynamic height
    )
    st.plotly_chart(fig, use_container_width=True)

    # Identify top category
    top_cat = df_category_distribution.iloc[0]["category"]

    # Display insight
    st.markdown(f"""
📌 **Insight:**  
Top category is **{top_cat}** dominating platform usage.
""")

    # Recommendation
    st.success(f"""
💡 **Recommendation:**  
• Strengthen **{top_cat} ecosystem**  
• Provide incentives and offers in this category  
""")

st.divider()


# -----------------------------
# Plot 4
# -----------------------------

# Subheading
st.subheader("📈 Growth Trend")

# Check if data exists
if df_growth_rate.empty:
    st.warning("No growth data available")
else:
    # Line chart for yearly transaction growth
    fig = px.line(
        df_growth_rate,
        x="year",
        y="total_amount",
        markers=True
    )
    st.plotly_chart(fig)

    # Calculate overall growth trend
    growth_trend = df_growth_rate["total_amount"].iloc[-1] - df_growth_rate["total_amount"].iloc[0]

    # Display insight
    st.markdown(f"""
📌 **Insight:**  
Overall transaction trend shows {'growth' if growth_trend > 0 else 'decline'} over the years.
""")

    # Recommendation
    st.success("""
💡 **Recommendation:**  
• Focus on sustaining long-term growth  
• Introduce retention strategies for users  
""")

st.divider()


# -----------------------------
# Plot 5
# -----------------------------

# Subheading
st.subheader("🔥 Heatmap (Year vs Quarter)")

# Create pivot table for heatmap visualization
pivot_table = df_total_insurance.pivot(
    index="year",
    columns="quarter",
    values="total_premium_amount"
).fillna(0)

# Check if data exists
if pivot_table.empty:
    st.warning("No heatmap data available")
else:
    # Create heatmap
    fig = px.imshow(pivot_table, text_auto=True)
    st.plotly_chart(fig)

    # Identify maximum value in heatmap
    max_value = pivot_table.values.max()

    # Display insight
    st.markdown(f"""
📌 **Insight:**  
Peak premium collection observed at value **{int(max_value)}**.
""")

    # Recommendation
    st.success("""
💡 **Recommendation:**  
• Focus on peak-performing periods  
• Align campaigns with high-performing quarters  
""")