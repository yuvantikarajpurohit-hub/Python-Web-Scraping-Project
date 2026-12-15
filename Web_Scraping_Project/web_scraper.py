
import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

# Website URL
base_url = "https://books.toscrape.com/"
next_url = base_url

# Store scraped data
books_data = []

# Scrape multiple pages
while next_url:

    print("Scraping:", next_url)

    response = requests.get(
        next_url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=20
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Find all books on the page
    books = soup.find_all("article", class_="product_pod")

    for book in books:

        # Extract title
        title = book.h3.a["title"]

        # Extract price
        price = book.find(
            "p", class_="price_color"
        ).get_text(strip=True)

        # Extract rating
        rating_element = book.find(
            "p", class_="star-rating"
        )
        rating = [
            cls for cls in rating_element["class"]
            if cls != "star-rating"
        ][0]

        # Extract availability
        availability = book.find(
            "p", class_="availability"
        ).get_text(strip=True)

        # Extract book URL
        book_url = urljoin(
            next_url, book.h3.a["href"]
        )

        books_data.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "Book_URL": book_url
        })

    # Find next page
    next_button = soup.find("li", class_="next")

    if next_button:
        next_url = urljoin(
            next_url,
            next_button.a["href"]
        )
    else:
        next_url = None

# Convert data into DataFrame
df = pd.DataFrame(books_data)

# Save as CSV
df.to_csv("books_dataset.csv", index=False)

print("\nScraping completed!")
print("Total books collected:", len(df))
print(df.head())
