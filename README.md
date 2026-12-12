# CodeAlpha_WebScraping

Task 1 of the CodeAlpha Data Analytics Internship.

## Objective
Scrape book data from [books.toscrape.com](https://books.toscrape.com) using Python and build a clean custom dataset.

## Tools
Python, Requests, BeautifulSoup, Pandas

## Data collected
title, price (GBP), star rating (1-5), availability, product URL

## How to run
```
pip install requests beautifulsoup4 pandas
python scraper.py
```
Output: `books_dataset.csv` (1000 books across 50 pages)

## How it works
1. Loops through every listing page until a 404 is returned
2. Parses each book card's HTML with BeautifulSoup
3. Cleans price and rating values
4. Saves everything to CSV with Pandas
