"""
data_cleaning.py
--------------------------------
Data Cleaning and Preprocessing Module

CodeAlpha Advanced Web Scraping Project

Functions:
- Load raw dataset
- Handle missing values
- Remove duplicates
- Clean text data
- Validate columns
- Save cleaned dataset
"""

import pandas as pd
import os

from config import (
    RAW_DATA_PATH,
    CLEAN_DATA_PATH
)

from utils import log_message



# ==============================
# Load Dataset
# ==============================

def load_dataset():

    try:

        df = pd.read_csv(
            RAW_DATA_PATH
        )

        print("\nRaw Dataset Loaded Successfully")

        print(df.head())

        return df


    except Exception as error:

        print(
            "Error loading dataset:",
            error
        )

        return None



# ==============================
# Dataset Information
# ==============================

def dataset_information(df):

    print("\nDataset Information")

    print(df.info())


    print("\nMissing Values")

    print(
        df.isnull().sum()
    )



# ==============================
# Cleaning Process
# ==============================

def clean_dataset(df):


    print("\nCleaning Started...")


    # Remove duplicate rows

    df.drop_duplicates(
        inplace=True
    )


    # Handle missing values

    df.fillna(
        {
            "Title": "Unknown",
            "Price": 0,
            "Rating": 0,
            "Availability": "Unknown"
        },
        inplace=True
    )



    # Clean Title Text

    df["Title"] = (
        df["Title"]
        .astype(str)
        .str.strip()
    )



    # Convert Price datatype

    df["Price"] = pd.to_numeric(
        df["Price"],
        errors="coerce"
    )



    # Convert Rating datatype

    df["Rating"] = pd.to_numeric(
        df["Rating"],
        errors="coerce"
    )



    # Remove invalid prices

    df = df[
        df["Price"] > 0
    ]



    print(
        "Cleaning Completed"
    )


    return df



# ==============================
# Save Clean Dataset
# ==============================

def save_clean_dataset(df):


    os.makedirs(
        "data",
        exist_ok=True
    )


    df.to_csv(
        CLEAN_DATA_PATH,
        index=False
    )


    log_message(
        "Clean dataset created successfully"
    )


    print(
        "\nCleaned Dataset Saved Successfully!"
    )

    print(df.head())




# ==============================
# Main Execution
# ==============================

if __name__ == "__main__":


    dataset = load_dataset()


    if dataset is not None:


        dataset_information(dataset)


        cleaned_data = clean_dataset(
            dataset
        )


        save_clean_dataset(
            cleaned_data
        )