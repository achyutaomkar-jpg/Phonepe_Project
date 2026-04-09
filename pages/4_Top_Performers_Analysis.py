# Import required libraries
import streamlit as st  # Used to build interactive web dashboards
import matplotlib.pyplot as plt  # Used for creating static visualizations
import seaborn as sns  # Used for advanced statistical visualizations

# -----------------------------
# Page Config
# -----------------------------

# Configure Streamlit page settings
st.set_page_config(
    page_title="Top Performers",  # Title displayed on browser tab
    layout="wide"  # Uses full-width layout for better visualization space
)




# Import the function to load top performers data from SQL module
from sql.top_performers_analysis import load_top_data

# Call the function to fetch data
# It returns:
# df_top_districts → district-level top transaction data
# df_top_states → state-level top transaction data
# top_user → top user data (based on user count)
df_top_districts, df_top_states, top_user = load_top_data()