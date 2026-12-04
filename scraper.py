import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


def scrape_products(url):
    response = requests.get(
        url,
        timeout=30,
        headers={"User-Agent": "Mozilla/5.0"}
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    products = []

    cards = soup.select("div.card.thumbnail")

    for card in cards:
        title_link = card.select_one("a.title")
        price_element = card.select_one('[itemprop="price"]')
        description_element = card.select_one("p.description")
        rating_element = card.select_one("[data-rating]")

        if not title_link:
            continue

        product = {
            "product_name": (
                title_link.get("title")
                or title_link.get_text(strip=True)
            ),
            "price": (
                float(price_element.get_text(strip=True).replace("$", "").strip())
                if price_element else None
            ),
            "description": (
                description_element.get_text(strip=True)
                if description_element else ""
            ),
            "product_url": (
                urljoin(url, title_link.get("href"))
                if title_link.get("href") else None
            ),
            "rating": (
                int(rating_element["data-rating"])
                if rating_element and rating_element.get("data-rating")
                else None
            )
        }

        products.append(product)

    return products


if __name__ == "__main__":
    url = "https://webscraper.io/test-sites/e-commerce/static"

    products = scrape_products(url)

    for product in products:
        print(product)
