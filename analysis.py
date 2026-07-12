"""
analysis.py
--------------------------------
Data Analysis Module

CodeAlpha Advanced Web Scraping Project

Functions:
- Analyze cleaned dataset
- Create custom datasets
- Generate insights
"""

import pandas as pd

from config import (
    CLEAN_DATA_PATH,
    TOP_EXPENSIVE_PATH,
    TOP_RATED_PATH,
    CATEGORY_SUMMARY_PATH
)

from utils import log_message



# ==============================
# Load Clean Dataset
# ==============================

def load_clean_data():

    df = pd.read_csv(
        CLEAN_DATA_PATH
    )

    print("\nClean Dataset Loaded")

    print(df.head())

    return df



# ==============================
# Basic Analysis
# ==============================

def basic_analysis(df):

    print("\nDataset Shape:")

    print(df.shape)


    print("\nDataset Statistics:")

    print(df.describe())



# ==============================
# Top Expensive Books Dataset
# ==============================

def create_expensive_books(df):


    top_expensive = (
        df
        .sort_values(
            by="Price",
            ascending=False
        )
        .head(10)
    )


    top_expensive.to_csv(
        TOP_EXPENSIVE_PATH,
        index=False
    )


    print(
        "\nTop Expensive Books Created"
    )



# ==============================
# Top Rated Books Dataset
# ==============================

def create_top_rated_books(df):


    top_rated = (
        df
        .sort_values(
            by="Rating",
            ascending=False
        )
        .head(10)
    )


    top_rated.to_csv(
        TOP_RATED_PATH,
        index=False
    )


    print(
        "Top Rated Books Created"
    )



# ==============================
# Category Summary Dataset
# ==============================

def create_category_summary(df):


    category_summary = (
        df
        .groupby("Rating")
        .agg(

            Total_Books=("Title","count"),

            Average_Price=("Price","mean")

        )
        .reset_index()
    )


    category_summary.to_csv(
        CATEGORY_SUMMARY_PATH,
        index=False
    )


    print(
        "Category Summary Created"
    )



# ==============================
# Main Execution
# ==============================

if __name__ == "__main__":


    log_message(
        "Analysis Started"
    )


    data = load_clean_data()


    basic_analysis(data)


    create_expensive_books(
        data
    )


    create_top_rated_books(
        data
    )


    create_category_summary(
        data
    )


    log_message(
        "Analysis Completed"
    )


    print(
        "\nAnalysis Completed Successfully!"
    )