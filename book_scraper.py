import requests
from bs4 import BeautifulSoup
import time
import csv

start_time = time.time()

all_books = []

for page_num in range(1, 51):
    url = f"http://books.toscrape.com/catalogue/page-{page_num}.html"
    response = requests.get(url)
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]
        price_text = book.find("p", class_="price_color").text
        price = float(price_text.replace("£", ""))
        rating = book.find("p", class_="star-rating")["class"][1]
        availability = book.find("p", class_="instock availability").text.strip()

        all_books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "availability": availability
        })

    print(f"Scraped page {page_num} - total books so far: {len(all_books)}")

end_time = time.time()
total_time = end_time - start_time

print(f"\nDone! Total books scraped: {len(all_books)}")
print(f"Total time taken: {total_time:.2f} seconds")


# ===== Export full dataset to CSV =====
with open("books_data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["title", "price", "rating", "availability"])
    writer.writeheader()
    writer.writerows(all_books)

print("Saved full data to books_data.csv")


# ===== Analysis =====
prices = [book["price"] for book in all_books]

average_price = sum(prices) / len(prices)
min_price = min(prices)
max_price = max(prices)

# Most common rating
rating_counts = {"One": 0, "Two": 0, "Three": 0, "Four": 0, "Five": 0}
for book in all_books:
    rating_counts[book["rating"]] += 1

most_common_rating = max(rating_counts, key=rating_counts.get)

# Top 5 cheapest and most expensive
sorted_by_price = sorted(all_books, key=lambda book: book["price"])
cheapest_5 = sorted_by_price[:5]
expensive_5 = sorted_by_price[-5:]


# ===== Write summary to text file =====
with open("analysis_summary.txt", "w", encoding="utf-8") as f:
    f.write("===== BOOK SCRAPER - ANALYSIS SUMMARY =====\n\n")
    f.write(f"Total books scraped: {len(all_books)}\n")
    f.write(f"Total time taken: {total_time:.2f} seconds\n\n")

    f.write(f"Average price: £{average_price:.2f}\n")
    f.write(f"Price range: £{min_price:.2f} - £{max_price:.2f}\n\n")

    f.write("Rating distribution:\n")
    for rating, count in rating_counts.items():
        f.write(f"  {rating} star(s): {count}\n")
    f.write(f"\nMost common rating: {most_common_rating} star(s)\n\n")

    f.write("Top 5 Cheapest Books:\n")
    for book in cheapest_5:
        f.write(f"  £{book['price']:.2f} - {book['title']}\n")

    f.write("\nTop 5 Most Expensive Books:\n")
    for book in expensive_5:
        f.write(f"  £{book['price']:.2f} - {book['title']}\n")

print("Saved analysis to analysis_summary.txt")