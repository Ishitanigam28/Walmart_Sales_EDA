import pandas as pd
import numpy as np

# ----------------------------------
# FUNCTION: Load Dataset
# ----------------------------------
def load_data(path):
    """
    Load the Walmart dataset from a CSV file.
    """
    try:
        df = pd.read_csv(path)
        print("Data loaded successfully.")
        return df
    except Exception as e:
        print(f"Error loading data: {e}")


# ----------------------------------
# FUNCTION: Clean Columns
# ----------------------------------
def clean_columns(df):
    """
    Standardize column names by:
    - Stripping spaces
    - Replacing spaces with underscores
    - Making all lowercase
    """
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    print("Column names cleaned.")
    return df


# ----------------------------------
# FUNCTION: Missing Value Report
# ----------------------------------
def missing_report(df):
    """
    Prints and returns a report of columns that have missing values.
    """
    missing = df.isnull().sum()
    missing = missing[missing > 0]
    print("Missing value report:\n", missing)
    return missing