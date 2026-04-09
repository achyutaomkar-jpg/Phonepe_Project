# Import required libraries
from sqlalchemy import create_engine  # Used to establish connection with MySQL database
import pandas as pd  # Used for data manipulation and DataFrame operations
import streamlit as st  # Used to build interactive dashboards
import plotly.express as px  # Used to create interactive charts

# Creating a connection to the MySQL database
engine = create_engine("mysql+pymysql://akash:akash123@localhost/Phonepe_Analysis")


# -----------------------------
# Load Data
# -----------------------------

# Function to fetch top-performing data from database
def load_top_data():
    
    # Query to get total transaction amount per state
    query_1 = """
    SELECT state, SUM(transaction_amount) AS total_amount
    FROM top_transaction
    GROUP BY state
    ORDER BY total_amount DESC;
    """
    
    # Execute query and load data into DataFrame
    df_top_states = pd.read_sql(query_1, con=engine).fillna(0)

    # Query to get transaction amount per district (state + district level)
    query_2 = """
    SELECT state, district, SUM(transaction_amount) AS total_amount
    FROM map_transaction
    GROUP BY state, district
    ORDER BY total_amount DESC;
    """
    
    df_top_districts = pd.read_sql(query_2, con=engine).fillna(0)

    # Query to get total user count per state
    query_3 = """
    SELECT state, SUM(count) AS total_users
    FROM top_user
    GROUP BY state
    ORDER BY total_users DESC;
    """
    
    df_top_users = pd.read_sql(query_3, con=engine).fillna(0)

    # Return all DataFrames
    return df_top_districts, df_top_states, df_top_users


# Calling function and storing results
df_top_districts, df_top_states, df_top_users = load_top_data()


# -----------------------------
# Title
# -----------------------------

# Setting dashboard title
st.title("🏆 Top Performers Dashboard")


# -----------------------------
# Sorting Data
# -----------------------------

# Sort states based on transaction amount
df_states = df_top_states.sort_values("total_amount", ascending=False).reset_index(drop=True)

# Sort districts based on transaction amount
df_districts = df_top_districts.sort_values("total_amount", ascending=False).reset_index(drop=True)

# Sort states based on user count
df_users = df_top_users.sort_values("total_users", ascending=False).reset_index(drop=True)


# -----------------------------
# Plot 1
# -----------------------------

# Subheading
st.subheader("👥 Top States by Transaction Amount")

# Check if data exists
if df_states.empty:
    st.warning("No data available")
else:
    
    # Create horizontal bar chart
    fig = px.bar(
        df_states,
        x="total_amount",
        y="state",
        orientation='h',
        height=30 * len(df_states)   # Dynamic height based on number of states
    )

    # Display chart
    st.plotly_chart(fig, use_container_width=True)

    # Extract top 3 and bottom 3 states
    top_states = df_states.head(3)["state"].tolist()
    bottom_states = df_states.tail(3)["state"].tolist()

    # Display insights
    st.markdown(f"""
📌 **Insight:**  
Top states are **{", ".join(top_states)}**.  
Lower-performing states include **{", ".join(bottom_states)}**.
""")

    # Display recommendations
    st.success(f"""
💡 **Recommendation:**  
• Focus premium services in **{", ".join(top_states)}**  
• Improve adoption strategies in **{", ".join(bottom_states)}**  
""")

# Divider for UI separation
st.divider()


# -----------------------------
# Plot 2
# -----------------------------

# Subheading
st.subheader("💰 Districts by Transaction Amount (Top, Mid, Bottom)")

# Check if data exists
if df_districts.empty:
    st.warning("No data available")
else:
    
    # Extract top 3 districts
    top_3 = df_districts.head(3)

    # Extract bottom 3 districts
    bottom_3 = df_districts.tail(3)

    # 🔥 Extract middle districts (4 rows around center)
    middle = df_districts.iloc[
        len(df_districts)//2 - 2 : len(df_districts)//2 + 2
    ]

    # Combine top, middle, and bottom data
    df_filtered = pd.concat([top_3, middle, bottom_3])

    # Remove duplicates (if any overlap happens)
    df_filtered = df_filtered.drop_duplicates().reset_index(drop=True)

    # Create bar chart
    fig = px.bar(
        df_filtered,
        x="total_amount",
        y="district",
        orientation='h',
        height=40 * len(df_filtered)
    )

    # Sort y-axis based on values
    fig.update_layout(yaxis={'categoryorder':'total ascending'})

    # Display chart
    st.plotly_chart(fig, use_container_width=True)

    # Extract insights
    top_districts = top_3["district"].tolist()
    bottom_districts = bottom_3["district"].tolist()

    # Display insights
    st.markdown(f"""
📌 **Insight:**  
Top districts are **{", ".join(top_districts)}**.  
Mid-performing districts provide stable contribution.  
Lowest performing districts are **{", ".join(bottom_districts)}**.
""")

    # Display recommendations
    st.success(f"""
💡 **Recommendation:**  
• Strengthen infrastructure in **{", ".join(top_districts)}**  
• Maintain engagement in mid-tier districts  
• Improve adoption in **{", ".join(bottom_districts)}**  
""")

st.divider()


# -----------------------------
# Plot 3
# -----------------------------

# Subheading
st.subheader("👤 Top States by User Count")

# Check if data exists
if df_users.empty:
    st.warning("No data available")
else:
    
    # Create bar chart
    fig = px.bar(
        df_users,
        x="total_users",
        y="state",
        orientation='h',
        height=30 * len(df_users)   # Dynamic height
    )

    # Display chart
    st.plotly_chart(fig, use_container_width=True)

    # Extract top and bottom states
    top_user_states = df_users.head(3)["state"].tolist()
    bottom_user_states = df_users.tail(3)["state"].tolist()

    # Display insights
    st.markdown(f"""
📌 **Insight:**  
Highest user base in **{", ".join(top_user_states)}**.  
Lower user adoption in **{", ".join(bottom_user_states)}**.
""")

    # Display recommendations
    st.success(f"""
💡 **Recommendation:**  
• Launch advanced features in **{", ".join(top_user_states)}**  
• Run awareness campaigns in **{", ".join(bottom_user_states)}**  
""")