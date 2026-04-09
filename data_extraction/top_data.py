# STEP 3:- DATA EXTRACTION FROM THE TOP FOLDERS

import os  # Used for working with file paths and directories
import json  # Used to read and parse JSON files
import pandas as pd  # Used for handling structured data (DataFrames)

# Function to extract data from top folders (similar to aggregated and map logic)
# Arguments:
# base_path → root directory
# subfolder → specific top folder path
# data_key → key like states/districts/pincodes
# data_type → transaction or user
def extract_top_data(base_path, subfolder, data_key, data_type):
    
    data_list = []  # List to store extracted records
    
    # Create full path for the given subfolder
    path = os.path.join(base_path, subfolder)
        
    # Loop through all folders inside the path
    for folder in os.listdir(path):
        folder_path = os.path.join(path, folder)
        
        # 🔹 INDIA LEVEL DATA (folders like 2020, 2021)
        if folder.isdigit():
            
            # Loop through files inside year folder
            for file in os.listdir(folder_path):
                
                # Process only JSON files
                if file.endswith(".json"):
                    
                    file_path = os.path.join(folder_path, file)
                    
                    # Open JSON file
                    with open(file_path, "r") as f:
                        data = json.load(f)  # Load JSON into dictionary
                        
                        try:
                            # Check if required data exists
                            if data.get("data") and data["data"].get(data_key):
                                
                                # Loop through each item
                                for item in data["data"][data_key]:
                                    
                                    # 🔸 TRANSACTION DATA
                                    if data_type == "transaction":
                                        
                                        # Extract metric dictionary
                                        metric = item.get("metric", {})
                                        
                                        # Append transaction record
                                        data_list.append({
                                            "state": item.get("entityName"),  # State/District name
                                            "level": data_key,  # Level (states/districts/pincodes)
                                            "year": int(folder),
                                            "quarter": int(file.strip(".json")),
                                            "count": metric.get("count", 0),
                                            "amount": metric.get("amount", 0)
                                        })
                                    
                                    # 🔸 USER DATA
                                    elif data_type == "user":
                                        
                                        # Append user record
                                        data_list.append({
                                            "state": item.get("name"),  # State/District name
                                            "level": data_key,
                                            "year": int(folder),
                                            "quarter": int(file.strip(".json")),
                                            "count": item.get("registeredUsers", 0)
                                        })
                        
                        # Handle errors without breaking execution
                        except Exception as e:
                            print("Error:", e)
        
        # 🔹 STATE LEVEL DATA
        elif folder == "state":
            
            # Loop through each state folder
            for state in os.listdir(folder_path):
                state_path = os.path.join(folder_path, state)
                
                # Loop through year folders inside state
                for year in os.listdir(state_path):
                    year_path = os.path.join(state_path, year)
                    
                    # Process only numeric year folders
                    if year.isdigit():
                        
                        # Loop through JSON files
                        for file in os.listdir(year_path):
                            
                            if file.endswith(".json"):
                                
                                file_path = os.path.join(year_path, file)
                                
                                # Open JSON file
                                with open(file_path, "r") as f:
                                    data = json.load(f)
                                    
                                    try:
                                        # Check if required data exists
                                        if data.get("data") and data["data"].get(data_key):
                                            
                                            # Loop through items
                                            for item in data["data"][data_key]:
                                                
                                                # Transaction data
                                                if data_type == "transaction":
                                                    
                                                    metric = item.get("metric", {})
                                                    
                                                    # Append transaction data
                                                    data_list.append({
                                                        "state": item.get("entityName"),
                                                        "level": data_key,
                                                        "year": int(year),
                                                        "quarter": int(file.strip(".json")),
                                                        "count": metric.get("count", 0),
                                                        "amount": metric.get("amount", 0)
                                                    })
                                                
                                                # User data
                                                elif data_type == "user":
                                                    
                                                    # Append user data
                                                    data_list.append({
                                                        "state": item.get("name"),
                                                        "level": data_key,
                                                        "year": int(year),
                                                        "quarter": int(file.strip(".json")),
                                                        "count": item.get("registeredUsers", 0)
                                                    })
                                    
                                    # Handle exceptions safely
                                    except Exception as e:
                                        print("Error:", e)

    # Convert collected list into DataFrame
    df = pd.DataFrame(data_list)
    
    # Convert amount column to integer if present
    if not df.empty and "amount" in df.columns:
        df["amount"] = df["amount"].astype("int64")

    return df  # Return final DataFrame



## Cleaning The Datasets

# Function to clean dataset
def clean_data(df):
    
    # 1. Remove duplicate rows
    df = df.drop_duplicates()

    # 2. Fill missing numeric values with 0
    df = df.fillna({
        col: 0 for col in df.select_dtypes(include=['number']).columns
    })

    # 3. Normalize column names (lowercase + remove spaces)
    df.columns = df.columns.str.lower().str.strip()

    # 4. Ensure consistent data types
    for col in df.columns:
        
        if "year" in col or "quarter" in col:
            df[col] = df[col].astype("int64")
        
        elif "count" in col or "users" in col:
            df[col] = df[col].astype("int64")
        
        elif "amount" in col:
            df[col] = df[col].astype("int64")

    return df  # Return cleaned DataFrame



# Function to extract all top datasets
def get_top_data():
    
    # Extract transaction data
    df_top_transactions = extract_top_data(
        base_path="../data",
        subfolder="top/transaction/country/india",
        data_key="states",
        data_type="transaction"
    )

    # Extract insurance data
    df_top_insurance = extract_top_data(
        base_path="../data",
        subfolder="top/insurance/country/india",
        data_key="states",
        data_type="transaction"
    )

    # Extract user data
    df_top_users = extract_top_data(
        base_path="../data",
        subfolder="top/user/country/india",
        data_key="states",
        data_type="user"
    )

    # Clean datasets
    df_top_transactions = clean_data(df_top_transactions)
    df_top_insurance = clean_data(df_top_insurance)
    df_top_users = clean_data(df_top_users)

    # Return all datasets
    return {
        "top_transaction": df_top_transactions,
        "top_insurance": df_top_insurance,
        "top_user": df_top_users
    }


# Import SQLAlchemy for database connection
from sqlalchemy import create_engine

# Create MySQL connection
engine = create_engine("mysql+pymysql://akash:akash123@localhost/Phonepe_Analysis")

# Extract data
data = get_top_data()


# Function to rename columns before inserting into database
def transform_columns(df, table_name):
    
    # For transaction and insurance tables
    if table_name in ["top_transaction", "top_insurance"]:
        df = df.rename(columns={
            "count": "transaction_count",
            "amount": "transaction_amount"
        })
    
    # For user table
    elif table_name == "top_users":
        df = df.rename(columns={
            "count": "user_count"
        })

    return df


# Load data into database
for table, df in data.items():
    
    df = transform_columns(df, table)  # Rename columns
    
    # Insert into SQL table
    df.to_sql(table, con=engine, if_exists="append", index=False)
    
    # Print success message
    print(f"{table} loaded successfully!")