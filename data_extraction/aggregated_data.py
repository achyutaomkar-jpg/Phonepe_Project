# STEP 1:- DATA EXTRACTION FROM THE AGGREGATED FOLDERS

import os  # Importing os module to work with file paths and directories
import json  # Importing json module to read and parse JSON files
import pandas as pd  # Importing pandas for handling tabular data (DataFrames)

# Creating a function to extract data from aggregated folders
# Arguments:
# base_path → root folder path
# subfolder → specific subfolder path inside base_path
# data_key → key to extract from JSON data
# data_type → type of data (transaction or user)
def extract_aggregated_data(base_path, subfolder, data_key, data_type):
    
    data_list = []  # Initializing an empty list to store extracted records
    
    # Creating the full path by combining base_path and subfolder
    path = os.path.join(base_path, subfolder) 
        
    # Looping through all folders inside the given path
    for folder in os.listdir(path):  
        folder_path = os.path.join(path, folder)  # Full path of each folder
        
        # Checking if the folder name is numeric (represents year folders like 2020, 2021)
        if folder.isdigit():
            
            # Loop through all files inside the year folder
            for file in os.listdir(folder_path):  
                
                # Process only JSON files
                if file.endswith(".json"):  
                    
                    file_path = os.path.join(folder_path, file)  # Full path of JSON file
                    
                    # Opening the JSON file in read mode
                    with open(file_path, "r") as f:  
                        data = json.load(f)  # Loading JSON content into Python dictionary
                        
                        try:
                            # Checking if "data" key exists and contains required data_key
                            if data.get("data") and data["data"].get(data_key):

                                # Loop through each item in the required data_key
                                for item in data["data"][data_key]:

                                    # If data type is transaction
                                    if data_type == "transaction":
                                        category = item.get("name")  # Extract category name

                                        # Loop through payment instruments inside the item
                                        for instrument in item.get("paymentInstruments", []):
                                            
                                            # Append extracted data as a dictionary to data_list
                                            data_list.append({
                                                "state": "India",  # Default state (since this is country-level)
                                                "year": int(folder),  # Convert folder (year) to integer
                                                "quarter": int(file.strip(".json")),  # Extract quarter from filename
                                                "category": category,
                                                "count": instrument.get("count", 0),  # Default 0 if missing
                                                "amount": instrument.get("amount", 0)
                                            })

                                    # If data type is user
                                    elif data_type == "user":
                                        
                                        # Append user-related data
                                        data_list.append({
                                            "state": "India",
                                            "year": int(folder),
                                            "quarter": int(file.strip(".json")),
                                            "brand": item.get("brand"),
                                            "count": item.get("count"),
                                            "percentage": item.get("percentage")
                                        })

                        # Catching errors to prevent program crash
                        except Exception as e:
                            print("Error:", e)
        
        # Handling case where data is organized by states instead of years
        elif folder == "state":
            
            # Loop through each state folder
            for state in os.listdir(folder_path):
                state_path = os.path.join(folder_path, state)
                
                # Loop through year folders inside each state
                for year in os.listdir(state_path):
                    year_path = os.path.join(state_path, year)
                    
                    # Process only numeric year folders
                    if year.isdigit():
                        
                        # Loop through JSON files inside year folder
                        for file in os.listdir(year_path):
                            
                            if file.endswith(".json"):
                                
                                file_path = os.path.join(year_path, file)
                                
                                # Open and read JSON file
                                with open(file_path, "r") as f:
                                    data = json.load(f)
                                    
                                    try:
                                        # Check if required data exists
                                        if data.get("data") and data["data"].get(data_key):
                                            
                                            # Loop through data items
                                            for item in data["data"][data_key]:
                                                
                                                # Transaction data processing
                                                if data_type == "transaction":
                                                    category = item.get("name")
                                                    
                                                    for instrument in item.get("paymentInstruments", []):
                                                        data_list.append({
                                                            "state": state,  # State-specific data
                                                            "year": int(year),
                                                            "quarter": int(file.strip(".json")),
                                                            "category": category,
                                                            "count": instrument.get("count", 0),
                                                            "amount": instrument.get("amount", 0)
                                                        })
                                                
                                                # User data processing
                                                elif data_type == "user":
                                                    data_list.append({
                                                        "state": state,
                                                        "year": int(year),
                                                        "quarter": int(file.strip(".json")),
                                                        "brand": item.get("brand"),
                                                        "count": item.get("count"),
                                                        "percentage": item.get("percentage")
                                                    })
                                    
                                    # Handle exceptions safely
                                    except Exception as e:
                                        print("Error:", e)

    # Convert collected data (list of dictionaries) into a pandas DataFrame
    df = pd.DataFrame(data_list)

    # Convert "amount" column to integer type if it exists and DataFrame is not empty
    if not df.empty and "amount" in df.columns:
        df["amount"] = df["amount"].astype("int64")

    return df  # Return the final DataFrame



## Cleaning The Datasets

# Function to clean the dataset
def clean_data(df):
    
    # 1. Remove duplicate rows
    df = df.drop_duplicates()

    # 2. Fill missing values in numeric columns with 0
    df = df.fillna({
        col: 0 for col in df.select_dtypes(include=['number']).columns
    })

    # 3. Standardize column names (lowercase and remove spaces)
    df.columns = df.columns.str.lower().str.strip()

    # 4. Ensure correct data types
    for col in df.columns:
        
        if "year" in col or "quarter" in col:
            df[col] = df[col].astype("int64")
        
        elif "count" in col or "users" in col:
            df[col] = df[col].astype("int64")
        
        elif "amount" in col:
            df[col] = df[col].astype("int64")

    return df  # Return cleaned DataFrame


# Function to extract all aggregated datasets
def get_aggregated_data():

    # Extract transaction data
    df_aggregated_transactions = extract_aggregated_data(
        base_path="../data",
        subfolder="aggregated/transaction/country/india",
        data_key="transactionData",
        data_type='transaction'
    )

    # Extract insurance data
    df_aggregated_insurance = extract_aggregated_data(
        base_path="../data",
        subfolder="aggregated/insurance/country/india",
        data_key="transactionData",
        data_type='transaction'
    )

    # Extract user data
    df_aggregated_users = extract_aggregated_data(
        base_path="../data",
        subfolder="aggregated/user/country/india",
        data_key="usersByDevice",
        data_type='user'
    )

    # Clean all datasets
    df_aggregated_transactions = clean_data(df_aggregated_transactions)
    df_aggregated_insurance = clean_data(df_aggregated_insurance)
    df_aggregated_users = clean_data(df_aggregated_users)

    # Return all datasets as a dictionary
    return {
        "aggregated_transaction": df_aggregated_transactions,
        "aggregated_insurance": df_aggregated_insurance,
        "aggregated_user": df_aggregated_users
    }


# Importing SQLAlchemy to connect Python with database
from sqlalchemy import create_engine

# Creating database connection (MySQL)
engine = create_engine("mysql+pymysql://akash:akash123@localhost/Phonepe_Analysis")

# Extracting all datasets
data = get_aggregated_data()


# Function to rename columns for consistency before loading into DB
def transform_columns(df, table_name):
    
    # For transaction and insurance tables
    if table_name in ["aggregated_transaction", "aggregated_insurance"]:
        df = df.rename(columns={
            "count": "transaction_count", 
            "amount": "transaction_amount"
        })
    
    # For user table
    elif table_name == "aggregated_user":
        df = df.rename(columns={
            "count": "user_count"
        })

    return df


# Loop through each dataset and load into database
for table, df in data.items():
    
    df = transform_columns(df, table)  # Apply column transformation
    
    # Insert data into SQL table
    df.to_sql(table, con=engine, if_exists="append", index=False)
    
    # Print success message
    print(f"{table} loaded successfully!")