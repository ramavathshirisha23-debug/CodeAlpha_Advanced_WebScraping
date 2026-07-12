"""
config.py
--------------------------------
Configuration file for Advanced Web Scraping Project
CodeAlpha Internship Project
"""

# ==============================
# Website Configuration
# ==============================

BASE_URL = "https://books.toscrape.com/"

# Pagination URL
# Example:
# page-1.html
# page-2.html
# page-3.html

BOOKS_URL = BASE_URL + "catalogue/page-{}.html"


# Number of pages to scrape
TOTAL_PAGES = 50


# ==============================
# Request Configuration
# ==============================

REQUEST_TIMEOUT = 15

REQUEST_DELAY = 1


# Browser identification
# Helps the website identify our request properly

HEADERS = {
    "User-Agent":
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 "
    "Chrome/120.0 Safari/537.36"
}


# ==============================
# File Paths
# ==============================

RAW_DATA_PATH = "data/raw_books_dataset.csv"

CLEAN_DATA_PATH = "data/cleaned_books_dataset.csv"


TOP_EXPENSIVE_PATH = (
    "data/top_expensive_books.csv"
)

TOP_RATED_PATH = (
    "data/top_rated_books.csv"
)

CATEGORY_SUMMARY_PATH = (
    "data/category_summary.csv"
)


# ==============================
# Logging Configuration
# ==============================

LOG_FILE = "logs/scraper.log"


# ==============================
# Chart Configuration
# ==============================

CHART_FOLDER = "charts/"