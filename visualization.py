"""
visualization.py
--------------------------------
Data Visualization Module

CodeAlpha Advanced Web Scraping Project

Creates:
- Price distribution chart
- Rating distribution chart
- Availability chart
- Category analysis chart
- Top 10 expensive books chart
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

from config import (
    CLEAN_DATA_PATH,
    CHART_FOLDER
)

from utils import log_message



# Create charts folder if not available

os.makedirs(
    CHART_FOLDER,
    exist_ok=True
)



# ==============================
# Load Dataset
# ==============================

def load_data():

    df = pd.read_csv(
        CLEAN_DATA_PATH
    )

    print(
        "Dataset loaded for visualization"
    )

    return df



# ==============================
# Price Distribution
# ==============================

def price_distribution(df):

    plt.figure(figsize=(8,5))

    plt.hist(
        df["Price"],
        bins=20
    )

    plt.title(
        "Price Distribution of Books"
    )

    plt.xlabel(
        "Price"
    )

    plt.ylabel(
        "Number of Books"
    )

    plt.savefig(
        CHART_FOLDER +
        "price_distribution.png"
    )

    plt.close()



# ==============================
# Rating Distribution
# ==============================

def rating_distribution(df):

    rating_count = (
        df["Rating"]
        .value_counts()
        .sort_index()
    )


    plt.figure(figsize=(8,5))

    plt.bar(
        rating_count.index,
        rating_count.values
    )

    plt.title(
        "Book Rating Distribution"
    )

    plt.xlabel(
        "Rating"
    )

    plt.ylabel(
        "Number of Books"
    )


    plt.savefig(
        CHART_FOLDER +
        "rating_distribution.png"
    )

    plt.close()



# ==============================
# Availability Analysis
# ==============================

def availability_chart(df):

    availability = (
        df["Availability"]
        .value_counts()
    )


    plt.figure(figsize=(8,5))


    plt.bar(
        availability.index,
        availability.values
    )


    plt.title(
        "Book Availability Analysis"
    )

    plt.xlabel(
        "Availability"
    )

    plt.ylabel(
        "Count"
    )


    plt.xticks(
        rotation=45
    )


    plt.savefig(
        CHART_FOLDER +
        "availability_chart.png",
        bbox_inches="tight"
    )

    plt.close()



# ==============================
# Category Distribution
# ==============================

def category_distribution(df):

    category = (
        df["Rating"]
        .value_counts()
        .sort_index()
    )


    plt.figure(figsize=(8,5))


    plt.bar(
        category.index,
        category.values
    )


    plt.title(
        "Books Distribution by Rating Category"
    )

    plt.xlabel(
        "Rating Category"
    )

    plt.ylabel(
        "Number of Books"
    )


    plt.savefig(
        CHART_FOLDER +
        "category_distribution.png"
    )

    plt.close()



# ==============================
# Top 10 Expensive Books
# ==============================

def top_expensive_books(df):

    top_books = (
        df
        .sort_values(
            "Price",
            ascending=False
        )
        .head(10)
    )


    plt.figure(figsize=(10,6))


    plt.barh(
        top_books["Title"],
        top_books["Price"]
    )


    plt.title(
        "Top 10 Most Expensive Books"
    )


    plt.xlabel(
        "Price"
    )


    plt.ylabel(
        "Book Title"
    )


    plt.gca().invert_yaxis()


    plt.xticks(
        rotation=45
    )


    plt.savefig(
        CHART_FOLDER +
        "top10_expensive_books.png",
        bbox_inches="tight"
    )


    plt.close()



# ==============================
# Main Execution
# ==============================

if __name__ == "__main__":


    log_message(
        "Visualization Started"
    )


    data = load_data()


    price_distribution(data)

    rating_distribution(data)

    availability_chart(data)

    category_distribution(data)

    top_expensive_books(data)


    log_message(
        "Visualization Completed"
    )


    print(
        "\nAll Charts Created Successfully!"
    )