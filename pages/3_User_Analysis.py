# Import required libraries
import streamlit as st  # Used to create interactive web dashboards
import matplotlib.pyplot as plt  # Used for static plotting (charts/graphs)
import seaborn as sns  # Used for advanced statistical visualizations

# -----------------------------
# Page Config
# -----------------------------

# Configure Streamlit page settings
st.set_page_config(
    page_title="Users Analysis",  # Title shown in the browser tab
    layout="wide"  # Expands layout to use full screen width
)




# Import function to load user-related data from SQL module
from sql.user_analysis import get_user_data

# Call the function to retrieve data
# It returns:
# df_user_growth → yearly user growth data
# df_active_users → quarterly active user data
df_user_growth, df_active_users = get_user_data()