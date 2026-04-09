## 📌 Project Workflow

This project follows a structured end-to-end data pipeline, starting from raw data extraction to building an interactive analytical dashboard.

### 🔹 1. Data Extraction

The raw data was sourced from a public GitHub repository and systematically extracted from multiple hierarchical folders (Aggregated, Map, and Top datasets). Custom Python scripts were used to parse JSON files and convert them into structured tabular format.

### 🔹 2. Data Transformation & Storage

The extracted data was cleaned, validated, and transformed using Pandas to ensure consistency in schema, data types, and missing values.
The processed data was then stored in a MySQL database, organized into multiple relational tables for efficient querying and analysis.

### 🔹 3. Data Analysis

SQL queries were used to perform exploratory data analysis (EDA), including:

* Trend analysis (yearly and quarterly)
* Category-wise distribution
* Geographic insights (state and district level)
* User growth and engagement patterns

These analyses helped in understanding the overall behavior and patterns in the dataset.

### 🔹 4. Data Visualization

Visualizations were created using Plotly and Streamlit to represent key insights in an intuitive and interactive manner. Charts such as bar graphs, line charts, pie charts, and heatmaps were used to highlight trends and comparisons.

### 🔹 5. Application Development

Finally, a multi-page interactive dashboard was developed using Streamlit.
The application allows users to explore:

* Transaction trends
* User growth patterns
* Geographic distribution
* Top-performing states and districts

The dashboard is designed to provide actionable insights with a clean and user-friendly interface.

---

## ⚙️ How to Use This Project

Follow the steps below to run this project locally:

### 🔹 Step 1: Data Extraction

Run all the scripts inside the `data_extraction` folder:

* `aggregated_extraction.py`
* `map_extraction.py`
* `top_extraction.py`

These scripts will extract and transform the raw JSON data into structured DataFrames.

---

### 🔹 Step 2: Database Setup

* Create a MySQL database (e.g., `Phonepe_Analysis`)
* Create tables corresponding to each dataset (each DataFrame will be stored as a separate table)
* Ensure your database connection string is correctly configured in the code

---

### 🔹 Step 3: Load Data into Database

* Execute the extraction scripts to automatically push the cleaned data into the database tables

---

### 🔹 Step 4: Run the Application

Start the Streamlit app using:

```bash
streamlit run app.py
```

---

### 🔹 Step 5: Explore Dashboard

* Navigate through different pages (Geographic, Transaction, User, Top Performers)
* Interact with charts and insights to analyze the data

---

## 🚀 Tech Stack

* **Python** – Data extraction, transformation, and processing
* **Pandas** – Data cleaning and manipulation
* **MySQL** – Data storage and querying
* **SQLAlchemy** – Database connectivity
* **Plotly** – Interactive visualizations
* **Streamlit** – Dashboard development

---

## 🎯 Outcome

This project demonstrates the complete lifecycle of a data analytics solution — from raw data ingestion to delivering business insights through an interactive dashboard.

---

## 👨‍💻 Author

**Akash Jalapati**
