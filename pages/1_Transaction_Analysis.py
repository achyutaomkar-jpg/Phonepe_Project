# Import required libraries
import streamlit as st  # Used to build interactive web dashboards
import matplotlib.pyplot as plt  # Used for creating static visualizations
import seaborn as sns  # Used for advanced statistical visualizations

# -----------------------------
# Page Config
# -----------------------------

# Configure the Streamlit page settings
st.set_page_config(
    page_title="Transaction Analysis",  # Title shown on browser tab
    layout="wide"  # Expands the layout to use full screen width
)




# Import the function that loads transaction-related data from SQL module
from sql.transaction_analysis import load_transaction_data

# Call the function to fetch all required datasets
# It returns multiple DataFrames:
# df_total_insurance → insurance trends
# df_total_transactions → transaction trends
# df_category_distribution → category-wise data
# df_growth_rate → yearly growth data
df_total_insurance, df_total_transactions, df_category_distribution, df_growth_rate = load_transaction_data()