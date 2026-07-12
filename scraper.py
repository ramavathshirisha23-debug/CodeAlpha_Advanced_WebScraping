"""
scraper.py
--------------------------------
Advanced Web Scraping Engine
CodeAlpha Internship Project

Uses:
- Requests
- BeautifulSoup
- Pandas

Features:
- Multi-page scraping
- HTML parsing
- Error handling
- Logging
- Dataset creation
"""

import pandas as pd
from datetime import datetime

from config import (
    BOOKS_URL,
    TOTAL_PAGES,
    RAW_DATA_PATH
)

from utils import (
    get_page,
    parse_html,
    log_message,
    clean_price,
    convert_rating,
    remove_duplicates
)



# ==============================
# Scraping Function
# ==============================

def scrape_books():

    books = []

    log_message("Scraping Started")


    for page in range(1, TOTAL_PAGES + 1):

        url = BOOKS_URL.format(page)

        print(
            f"Scraping Page {page}/{TOTAL_PAGES}"
        )


        html = get_page(url)


        if html is None:

            log_message(
                f"Failed Page {page}"
            )

            continue



        soup = parse_html(html)



        # Finding book containers
        book_cards = soup.find_all(
            "article",
            class_="product_pod"
        )



        for book in book_cards:


            try:

                title = (
                    book
                    .find("h3")
                    .find("a")
                    ["title"]
                )


                price = (
                    book
                    .find(
                        "p",
                        class_="price_color"
                    )
                    .text
                )


                rating = (
                    book
                    .find("p")
                    ["class"][1]
                )


                availability = (
                    book
                    .find(
                        "p",
                        class_="instock availability"
                    )
                    .text
                    .strip()
                )



                books.append({

                    "Title": title,

                    "Price": clean_price(price),

                    "Rating": convert_rating(rating),

                    "Availability": availability,

                    "Scraped_Date":
                    datetime.now()

                })


            except Exception as error:

                log_message(
                    f"Error extracting book: {error}"
                )



    return books




# ==============================
# Save Dataset
# ==============================

def save_dataset(data):


    data = remove_duplicates(data)


    df = pd.DataFrame(data)



    df.to_csv(
        RAW_DATA_PATH,
        index=False
    )


    log_message(
        "Raw dataset created successfully"
    )


    print(
        "\nDataset Created Successfully!"
    )

    print(df.head())




# ==============================
# Main Execution
# ==============================

if __name__ == "__main__":


    scraped_data = scrape_books()


    save_dataset(scraped_data)