"""
utils.py
--------------------------------
Utility functions for Advanced Web Scraping Project
CodeAlpha Internship Project
"""

import requests
import logging
import time
import re

from bs4 import BeautifulSoup

from config import (
    HEADERS,
    REQUEST_TIMEOUT,
    REQUEST_DELAY,
    LOG_FILE
)


# ==============================
# Logging Configuration
# ==============================

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def log_message(message):
    """
    Save messages into log file
    """

    logging.info(message)



# ==============================
# Website Request Handler
# ==============================

def get_page(url):
    """
    Fetch HTML content from website

    Features:
    - Custom headers
    - Timeout handling
    - Error handling
    """

    try:

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=REQUEST_TIMEOUT
        )

        response.raise_for_status()

        time.sleep(REQUEST_DELAY)

        return response.text


    except requests.exceptions.RequestException as error:

        logging.error(
            f"Request failed: {url} | {error}"
        )

        return None



# ==============================
# HTML Parser
# ==============================

def parse_html(html):
    """
    Convert HTML into BeautifulSoup object
    """

    soup = BeautifulSoup(
        html,
        "lxml"
    )

    return soup



# ==============================
# Price Cleaning Function
# ==============================

def clean_price(price):
    """
    Convert price text into number

    Example:
    £51.77 -> 51.77
    """

    value = re.sub(
        r"[^0-9.]",
        "",
        price
    )

    return float(value)



# ==============================
# Rating Conversion Function
# ==============================

def convert_rating(rating):
    """
    Convert star rating words into numbers
    """

    rating_map = {

        "Zero": 0,
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5

    }


    return rating_map.get(
        rating,
        0
    )



# ==============================
# Duplicate Removal
# ==============================

def remove_duplicates(data):
    """
    Remove duplicate books
    based on title
    """

    unique_books = []

    titles = set()


    for book in data:

        if book["Title"] not in titles:

            unique_books.append(book)

            titles.add(
                book["Title"]
            )


    return unique_books