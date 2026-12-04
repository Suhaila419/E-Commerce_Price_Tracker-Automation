from fastapi import FastAPI
from scraper import scrape_products

app = FastAPI()

@app.get("/scrape")
def scrape():
    url = "https://webscraper.io/test-sites/e-commerce/static"

    products = scrape_products(url)

    return {
        "count": len(products),
        "products": products
    }