

import time
import requests
import csv
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/catalogue/"
PAGE_URL = BASE_URL + "page-{}.html"
HEADERS = {"User-Agent": "Mozilla/5.0 (educational scraping project)"}
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def parse_page(html):
    """Extract all books from one listing page."""
    soup = BeautifulSoup(html, "html.parser")
    books = []
    for item in soup.select("article.product_pod"):
        link = item.h3.a
        rating_word = item.select_one("p.star-rating")["class"][1]
        price_text = item.select_one("p.price_color").get_text(strip=True)
        books.append({
            "title": link["title"],
            "price_gbp": float(price_text.replace("£", "").replace("Â", "")),
            "rating": RATING_MAP.get(rating_word),
            "availability": item.select_one("p.instock.availability").get_text(strip=True),
            "url": BASE_URL + link["href"],
        })
    return books


def scrape_all():
    all_books, page = [], 1
    while True:
        resp = requests.get(PAGE_URL.format(page), headers=HEADERS, timeout=15)
        if resp.status_code == 404:  # no more pages
            break
        resp.raise_for_status()
        resp.encoding = "utf-8"
        books = parse_page(resp.text)
        all_books.extend(books)
        print(f"Page {page}: {len(books)} books scraped")
        page += 1
        time.sleep(1)  # be polite to the server
    return all_books


# 
def main():
    data = scrape_all()

    # Remove duplicates (replaces df.drop_duplicates)
    seen = set()
    unique_data = []
    for row in data:
        row_tuple = tuple(row.items())
        if row_tuple not in seen:
            seen.add(row_tuple)
            unique_data.append(row)

    # Save to CSV (replaces df.to_csv)
    if unique_data:
        with open("books_dataset.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=unique_data[0].keys())
            writer.writeheader()
            writer.writerows(unique_data)

    print(f"\nDone! {len(unique_data)} books saved to books_dataset.csv")
    for book in unique_data[:5]:
        print(book)



if __name__ == "__main__":
    main()