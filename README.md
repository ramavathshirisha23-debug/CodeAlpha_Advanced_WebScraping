# CodeAlpha Advanced Web Scraping Project

## Project Overview

This project is an advanced web scraping and data analysis system developed as part of the CodeAlpha Internship Program.

The project collects book-related information from a public website using Python web scraping techniques, processes the collected data, creates customized datasets, performs analysis, and generates visual insights.

---

## Objectives

* Extract data from public web pages using Python libraries.
* Understand and handle HTML structures.
* Navigate multiple web pages to collect accurate information.
* Clean and preprocess scraped datasets.
* Create customized datasets for analysis requirements.
* Generate visual reports using data visualization techniques.

---

## Technologies Used

### Programming Language

* Python

### Web Scraping Libraries

* Requests
* BeautifulSoup4
* lxml

### Data Processing Libraries

* Pandas
* NumPy

### Visualization Library

* Matplotlib

---

## Project Structure

```
CodeAlpha_Advanced_WebScraping/

├── scraper.py
├── config.py
├── utils.py
├── data_cleaning.py
├── analysis.py
├── visualization.py
├── requirements.txt
├── README.md

├── data/
│   ├── raw_books_dataset.csv
│   ├── cleaned_books_dataset.csv
│   ├── top_expensive_books.csv
│   ├── top_rated_books.csv
│   └── category_summary.csv

├── logs/
│   └── scraper.log

├── charts/
│   ├── price_distribution.png
│   ├── rating_distribution.png
│   ├── category_distribution.png
│   ├── availability_chart.png
│   └── top10_expensive_books.png

├── screenshots/

└── docs/
    └── project_report.pdf
```

---

## Web Scraping Implementation

The project uses:

* Requests library to send HTTP requests.
* BeautifulSoup to parse HTML content.
* lxml parser for faster HTML processing.

The scraper extracts:

* Book Title
* Price
* Rating
* Availability
* Scraping Date

The scraper handles:

* HTML tags
* CSS classes
* Attributes
* Multi-page navigation

---

## Data Processing

The raw dataset is cleaned using `data_cleaning.py`.

Cleaning operations include:

* Removing duplicate records
* Handling missing values
* Cleaning text fields
* Converting numerical values
* Preparing analysis-ready datasets

---

## Custom Datasets Created

The project creates customized datasets:

### cleaned_books_dataset.csv

Processed dataset ready for analysis.

### top_expensive_books.csv

Contains books with the highest prices.

### top_rated_books.csv

Contains highest-rated books.

### category_summary.csv

Contains summarized analytical information.

---

## Data Visualization

The visualization module generates:

* Price distribution chart
* Rating distribution chart
* Availability analysis chart
* Category distribution chart
* Top 10 expensive books chart

---

## Alternative No-Code Tools

If coding is not preferred, similar web scraping tasks can be performed using:

### Octoparse

A visual web scraping tool that allows users to extract website data without programming.

### ParseHub

A point-and-click scraping tool used for extracting structured data from web pages.

---

## How to Run the Project

Install dependencies:

```
pip install -r requirements.txt
```

Run web scraper:

```
python scraper.py
```

Clean dataset:

```
python data_cleaning.py
```

Perform analysis:

```
python analysis.py
```

Generate charts:

```
python visualization.py
```

---

## Final Outcome

The project successfully demonstrates:

* Advanced web scraping
* Dataset creation
* Data cleaning
* Data analysis
* Data visualization

Developed for:
**CodeAlpha Internship Program**
