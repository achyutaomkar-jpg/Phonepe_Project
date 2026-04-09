# Import required libraries
import streamlit as st  # Used to build interactive dashboards
import matplotlib.pyplot as plt  # Used for creating static plots
import seaborn as sns  # Used for advanced statistical visualizations

# -----------------------------
# Page Config
# -----------------------------

# Configure Streamlit page settings
st.set_page_config(
    page_title="Geographic Analysis",  # Title displayed on browser tab
    layout="wide"  # Use full-width layout for better visualization space
)

# -----------------------------
# App Title
# -----------------------------




# Importing the function to load geographical data from SQL module
from sql.geographic_analysis import load_geographical_data

# Calling the function to retrieve data
# It returns multiple DataFrames:
# df_statewise_transaction → state-level transaction data
# df_statewise_insurance → state-level insurance data
# df_districtwise_transaction → district-level transaction data
# df_districtwise_insurance → district-level insurance data
df_statewise_transaction, df_statewise_insurance, df_districtwise_transaction, df_districtwise_insurance = load_geographical_data()