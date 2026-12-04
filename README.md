# E-Commerce Price Tracker & Automation Pipeline

##  Project Overview

This project is an automated E-commerce Product Tracking System that collects product information from an online store, processes the extracted data, and manages it in Google Sheets using workflow automation.

The system combines **Python Web Scraping, FastAPI, and Activepieces** to automate product data collection, synchronization, and email notifications.

Instead of manually collecting and updating product information, the system automatically scrapes product details and keeps the Google Sheets database synchronized.

##  System Architecture

The project consists of three main components:

1. **Python Web Scraper:** Extracts product information using Requests and BeautifulSoup.
2. **FastAPI Backend:** Exposes the scraper through an HTTP endpoint.
3. **Activepieces Automation:** Connects the API with Google Sheets and Gmail to automate data management and notifications.

##  Automation Pipeline

### 1. Product Data Extraction (Python)

The scraping module uses:

- **Requests:** Sends HTTP requests to the target website.
- **BeautifulSoup:** Parses the HTML content.
- **CSS Selectors:** Locates product information within HTML elements.
- **URL Join:** Converts relative product links into absolute URLs.

The scraper extracts the following information:

| Field | Description |
|---|---|
| Product Name | Product title |
| Price | Product price |
| Description | Product description |
| Product URL | Direct link to the product |
| Rating | Product rating |

### 2. FastAPI Backend

The scraper is integrated into a FastAPI application to make the extracted data accessible through an API endpoint.

**Endpoint:**

`GET /scrape`

When the endpoint is called:

1. FastAPI invokes the `scrape_products()` function.
2. The scraper collects product information from the target website.
3. The API returns the extracted products as JSON.

**Example Response:**

```json
{
  "count": 2,
  "products": [
    {
      "product_name": "Product Name",
      "price": 120.0,
      "description": "Product description",
      "product_url": "https://example.com/product",
      "rating": 4
    }
  ]
}
```

### 3. Daily Automation Workflow (Activepieces)

An automated workflow runs every day to collect and synchronize product data.

**Workflow Steps:**

1. **Schedule Trigger:** Starts the workflow automatically every day.
2. **Get Current Date:** Retrieves the current date using the Date Helper.
3. **HTTP Request:** Sends a GET request to the FastAPI `/scrape` endpoint.
4. **Loop on Items:** Iterates through the extracted products individually.
5. **Find Rows:** Searches Google Sheets for an existing product record.
6. **Router:** Checks whether the product already exists.
7. **Update Row:** Updates the existing product information if a matching record is found.
8. **Add Row:** Inserts a new record if the product does not exist.

This ensures that existing records are updated instead of duplicated, while newly discovered products are added automatically.

### 4. Form-Based Email Notification Workflow

A separate automation workflow handles user form submissions.

**Workflow Steps:**

1. **Google Forms Trigger:** Starts when a new form response is submitted.
2. **Find Rows:** Searches Google Sheets for the corresponding product record.
3. **Update Row:** Updates the matching record based on the submitted information.
4. **Router:** Evaluates the configured conditions.
5. **Send Email:** Sends an email notification through Gmail when the configured condition is satisfied.

This workflow connects user submissions with the product database and email notifications.

##  Technologies Used

- **Python**
- **Requests**
- **BeautifulSoup4**
- **FastAPI**
- **Activepieces**
- **Google Sheets**
- **Google Forms**
- **Gmail**
- **REST API**
- **JSON**

##  Running the Backend Locally

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <project-folder>
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install fastapi uvicorn requests beautifulsoup4
```

### 4. Start the FastAPI Server

```bash
uvicorn main:app --reload
```

### 5. Test the API

Open the following URL in your browser:

`http://127.0.0.1:8000/scrape`

You can also explore the API documentation at:

`http://127.0.0.1:8000/docs`

##  Key Features

- Automated product data extraction.
- REST API integration using FastAPI.
- Scheduled daily scraping.
- Automated Google Sheets synchronization.
- Duplicate prevention through product lookup.
- Automatic insertion of newly discovered products.
- Form-triggered data updates.
- Automated email notifications.

##  Project Objective

The main objective of this project is to demonstrate how Python-based web scraping can be integrated with REST APIs and no-code automation platforms to build a practical end-to-end data collection and management system.

