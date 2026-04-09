# STEP 2:- DATA EXTRACTION FROM THE MAP FOLDERS

import os  # Used for interacting with the file system (folders, paths)
import json  # Used to read and parse JSON files
import pandas as pd  # Used for data manipulation and creating DataFrames

# This function extracts data from map folders (similar to aggregated extraction)
# Arguments:
# base_path → root directory
# subfolder → specific map folder path
# data_key → key to extract from JSON
# data_type → type of data (transaction or user)
def extract_map_data(base_path, subfolder, data_key, data_type):
    
    data_list = []  # Empty list to store extracted records
    
    # Creating full path to the required subfolder
    path = os.path.join(base_path, subfolder)
    
    # Loop through all folders inside the path
    for folder in os.listdir(path):
        folder_path = os.path.join(path, folder)
        
        # 🔹 INDIA LEVEL DATA (folder names like 2020, 2021)
        if folder.isdigit():
            
            # Loop through files inside year folder
            for file in os.listdir(folder_path):
                
                # Process only JSON files
                if file.endswith(".json"):
                    
                    file_path = os.path.join(folder_path, file)
                    
                    # Open JSON file
                    with open(file_path, "r") as f:
                        data = json.load(f)  # Load JSON data into dictionary
                        
                        try:
                            # Check if required data exists
                            if data.get("data") and data_key in data["data"]:
                                
                                # Loop through each item in the data_key
                                for item in data["data"][data_key]:
                                    
                                    # If transaction data
                                    if data_type == 'transaction':
                                        
                                        district = item.get("name")  # Extract district name
                                        
                                        # Extract metric data (list format)
                                        metric = item.get("metric", [0, 0])
                                        
                                        # Check if metric is valid list
                                        if isinstance(metric, list) and len(metric) > 0:
                                            count = metric[0].get("count", 0)  # Transaction count
                                            amount = metric[0].get("amount", 0)  # Transaction amount
                                        else:
                                            count, amount = 0, 0  # Default values
                                    
                                        # Append extracted transaction data
                                        data_list.append({
                                            "state": "India",
                                            "district": district,
                                            "year": int(folder),
                                            "quarter": int(file.strip(".json")),
                                            "count": count,
                                            "amount": amount
                                        })
                                    
                                    # If user data
                                    elif data_type == 'user':
                                        
                                        # Extract hoverData (dictionary format)
                                        hover_data = data["data"].get("hoverData", {})

                                        # Loop through each district in hover data
                                        for district, values in hover_data.items():
                                            
                                            # Append extracted user data
                                            data_list.append({
                                                "state": "India",
                                                "district": district,
                                                "year": int(folder),
                                                "quarter": int(file.strip(".json")),
                                                "Users": values.get("registeredUsers", 0),
                                                "App_Status": values.get("appOpens", 0)
                                            })
                        
                        # Handle errors safely
                        except Exception as e:
                            print("Error:", e)
        
        # 🔹 STATE LEVEL DATA
        elif folder == "state":
            
            # Loop through each state
            for state in os.listdir(folder_path):
                state_path = os.path.join(folder_path, state)
                
                # Loop through year folders inside each state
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
                                        if data.get("data") and data_key in data["data"]:
                                            
                                            # Loop through items
                                            for item in data["data"][data_key]:
                                                
                                                # Transaction data
                                                if data_type == 'transaction':
                                                    district = item.get("name")
                                                    metric = item.get("metric", [])

                                                    # Validate metric structure
                                                    if isinstance(metric, list) and len(metric) > 0:
                                                        count = metric[0].get("count", 0)
                                                        amount = metric[0].get("amount", 0) 
                                                    else:
                                                        count, amount = 0, 0
                                                
                                                    # Append transaction data
                                                    data_list.append({
                                                        "state": state,
                                                        "district": district,
                                                        "year": int(year),
                                                        "quarter": int(file.strip(".json")),
                                                        "count": count,
                                                        "amount": amount
                                                    })
                                                
                                                # User data
                                                elif data_type == 'user':
                                                    hover_data = data["data"].get("hoverData", {})

                                                    # Loop through districts
                                                    for district, values in hover_data.items():
                                                        
                                                        # Append user data
                                                        data_list.append({
                                                            "state": state,
                                                            "district": district,
                                                            "year": int(year),
                                                            "quarter": int(file.strip(".json")),
                                                            "Users": values.get("registeredUsers", 0),
                                                            "App_Status": values.get("appOpens", 0)
                                                        })
                                    
                                    # Handle exceptions
                                    except Exception as e:
                                        print("Error:", e)

    # Convert list of dictionaries into DataFrame
    df = pd.DataFrame(data_list)
    
    # Convert amount column to integer if present
    if not df.empty and "amount" in df.columns:
        df["amount"] = df["amount"].astype("int64")

    return df  # Return DataFrame



## Cleaning The Datasets

# Function to clean dataset
def clean_data(df):
    
    # 1. Remove duplicate rows
    df = df.drop_duplicates()

    # 2. Fill missing numeric values with 0
    df = df.fillna({
        col: 0 for col in df.select_dtypes(include=['number']).columns
    })

    # 3. Standardize column names (lowercase, remove spaces)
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



# Function to extract all map datasets
def get_map_data():
    
    # Extract transaction data
    df_map_transactions = extract_map_data(
        base_path="../data",
        subfolder="map/transaction/hover/country/india",
        data_key="hoverDataList",
        data_type="transaction"
    )

    # Extract insurance data
    df_map_insurance = extract_map_data(
        base_path="../data",
        subfolder="map/insurance/hover/country/india",
        data_key="hoverDataList",
        data_type="transaction"
    )

    # Extract user data
    df_map_users = extract_map_data(
        base_path="../data",
        subfolder="map/user/hover/country/india",
        data_key="hoverData",
        data_type="user"
    )

    # Clean all datasets
    df_map_transactions = clean_data(df_map_transactions)
    df_map_insurance = clean_data(df_map_insurance)
    df_map_users = clean_data(df_map_users)

    # Return all DataFrames as dictionary
    return {
        "map_transaction": df_map_transactions,
        "map_insurance": df_map_insurance,
        "map_user": df_map_users
    }


# Import SQLAlchemy for database connection
from sqlalchemy import create_engine

# Create MySQL connection engine
engine = create_engine("mysql+pymysql://akash:akash123@localhost/Phonepe_Analysis")

# Extract all map data
data = get_map_data()


# Function to rename columns before inserting into database
def transform_columns(df, table_name):
    
    # For transaction and insurance tables
    if table_name in ["map_transaction", "map_insurance"]:
        df = df.rename(columns={
            "count": "transaction_count",
            "amount": "transaction_amount"
        })
    
    # For user table
    elif table_name == "map_user":
        df = df.rename(columns={
            "count": "user_count"
        })

    return df


# Load data into database tables
for table, df in data.items():
    
    df = transform_columns(df, table)  # Adjust column names
    
    # Insert data into SQL table
    df.to_sql(table, con=engine, if_exists="append", index=False)
    
    # Print success message
    print(f"{table} loaded successfully!")