# Import required libraries
from sqlalchemy import create_engine  # Used to connect Python with MySQL database
import pandas as pd  # Used for data manipulation and DataFrame operations
import streamlit as st  # Used for building interactive dashboards
import plotly.express as px  # Used for creating visualizations

# Establish database connection
engine = create_engine("mysql+pymysql://akash:akash123@localhost/Phonepe_Analysis")


# -----------------------------
# Load Data
# -----------------------------

# Function to fetch user-related data from database
def get_user_data():
    
    # Query to calculate yearly user growth using LAG (previous year comparison)
    query_1 = """
    SELECT 
        year,
        total_users,
        prev_year_users,
        ROUND(
            (total_users - prev_year_users) / prev_year_users * 100,
            2
        ) AS growth_percentage
    FROM (
        SELECT 
            year,
            SUM(user_count) AS total_users,
            LAG(SUM(user_count)) OVER (ORDER BY year) AS prev_year_users
        FROM aggregated_user
        GROUP BY year
    ) t
    ORDER BY year;
    """

    # Execute query and load into DataFrame
    df_user_growth = pd.read_sql(query_1, con=engine).fillna(0)

    # Query to get total users per year and quarter
    query_2 = """
    SELECT 
        year,
        quarter,
        SUM(user_count) AS total_users
    FROM aggregated_user
    GROUP BY year, quarter
    ORDER BY year, quarter DESC;
    """

    # Load data into DataFrame
    df_active_users = pd.read_sql(query_2, con=engine).fillna(0)

    # Return both DataFrames
    return df_user_growth, df_active_users


# Calling function and storing results
df_user_growth, df_active_users = get_user_data()


# -----------------------------
# Title
# -----------------------------

# Set dashboard title
st.title("👥 User Analysis Dashboard")


# -----------------------------
# Plot 1
# -----------------------------

# Subheading
st.subheader("📈 User Growth Over Time")

# Check if data exists
if df_user_growth.empty:
    st.warning("No growth data available")
else:
    
    # Create line chart showing user growth over years
    fig = px.line(
        df_user_growth,
        x="year",
        y="total_users",
        markers=True
    )
    
    # Display chart
    st.plotly_chart(fig)

    # Calculate overall growth (last year - first year)
    growth = df_user_growth["total_users"].iloc[-1] - df_user_growth["total_users"].iloc[0]

    # Display dynamic insight
    st.markdown(f"""
📌 **Insight:**  
User base shows an overall **{'increase' if growth > 0 else 'decline'}** over time.
""")

    # Display recommendation
    st.success("""
💡 **Recommendation:**  
• Focus on user retention strategies  
• Introduce new features to sustain growth  
""")

# Divider for UI separation
st.divider()


# -----------------------------
# Plot 2
# -----------------------------

# Subheading
st.subheader("🧩 User Distribution by Quarter")

# Group users by quarter (aggregating across years)
df_q = df_active_users.groupby("quarter")["total_users"].sum().reset_index()

# Check if data exists
if df_q.empty:
    st.warning("No data available")
else:
    
    # Create pie chart
    fig = px.pie(
        df_q,
        names="quarter",
        values="total_users"
    )
    
    # Display chart
    st.plotly_chart(fig)

    # Identify highest and lowest quarters
    max_q = df_q.loc[df_q["total_users"].idxmax(), "quarter"]
    min_q = df_q.loc[df_q["total_users"].idxmin(), "quarter"]

    # Display insight
    st.markdown(f"""
📌 **Insight:**  
Quarter **Q{max_q}** has highest user activity, while **Q{min_q}** has lowest.
""")

    # Display recommendation
    st.success(f"""
💡 **Recommendation:**  
• Optimize platform performance during **Q{max_q} peak**  
• Run engagement campaigns in **Q{min_q}**  
""")