# **What is Web Scraping?**

**Web scraping** is the process of automatically extracting data from websites using a program or software instead of manually copying and pasting information.

For example, suppose you want to collect the names and prices of 1,000 products from an e-commerce website. Instead of collecting them manually, you can write a Python program to extract that information automatically.

## **1. How does web scraping work?**

**Python Program**

Send HTTP request

**Website Server**

Receive HTML response

**Parse HTML**

BeautifulSoup

**Extract Required Data**

Names, prices, links, text

**Store Data**

CSV, Excel, JSON or MySQL

## **2. Where is web scraping used?**

- **Price comparison:** Collecting product prices from different websites.
- **Job portals:** Collecting job openings and requirements.
- **Data science:** Collecting datasets for analysis.
- **Artificial intelligence:** Collecting permitted data for model training.
- **News aggregation:** Collecting news headlines and articles where permitted.
- **Market research:** Collecting product reviews and market information.
- **Real estate:** Collecting property listings and prices.

## **3. Python libraries used for web scraping**

| Library       | Purpose                                         |
| ------------- | ----------------------------------------------- |
| Requests      | Sends HTTP requests to websites                 |
| BeautifulSoup | Parses HTML and extracts data                   |
| Selenium      | Automates browsers and handles dynamic websites |
| Scrapy        | Builds large-scale web scraping applications    |
| Playwright    | Automates modern browsers                       |
| Pandas        | Organizes and processes extracted data          |

## **4. Practical example using Python**

### **Step 1: Install libraries**

```
pip install requests beautifulsoup4
```

### **Step 2: Write Python code**

```
import requestsfrom bs4 import BeautifulSoupurl = "https://example.com"response = requests.get(url)soup = BeautifulSoup(response.text, "html.parser")heading = soup.find("h1")print(heading.text)
```

**Output:**

```
Example Domain
```

### **Step 3: Understand the code**

| Code                | Explanation                    |
| ------------------- | ------------------------------ |
| `requests.get(url)` | Sends a request to the website |
| `response.text`     | Returns HTML content           |
| `BeautifulSoup()`   | Parses HTML content            |
| `soup.find("h1")`   | Finds the first h1 element     |
| `heading.text`      | Extracts text from the element |

## **5. Important BeautifulSoup methods**

| Method         | Purpose                            |
| -------------- | ---------------------------------- |
| `find()`       | Finds the first matching element   |
| `find_all()`   | Finds all matching elements        |
| `select()`     | Finds elements using CSS selectors |
| `select_one()` | Finds the first CSS selector match |
| `get_text()`   | Extracts text                      |
| `get()`        | Extracts an attribute value        |
| `prettify()`   | Displays formatted HTML            |

## **6. Types of web scraping**

| Static web scraping        | Dynamic web scraping                           |
| -------------------------- | ---------------------------------------------- |
| Data is available in HTML  | Data may be loaded through JavaScript          |
| Relatively easy            | Relatively complex                             |
| Generally faster           | Generally slower when using browser automation |
| Requests and BeautifulSoup | Selenium or Playwright                         |

## **7. Web scraping vs API**

| Web scraping                          | API                                      |
| ------------------------------------- | ---------------------------------------- |
| Extracts data from web pages          | Retrieves data through defined endpoints |
| Usually receives HTML                 | Usually receives JSON or XML             |
| Requires HTML parsing                 | Generally provides structured data       |
| Website layout changes can break code | Uses a defined interface                 |
| May have access restrictions          | May require an API key                   |

## **8. Project ideas for practice**

- Job vacancy scraper
- Product price comparison system
- News headline collector
- Weather data collector
- Book information scraper
- Web scraping with Python and MySQL

You can practice web scraping on these dedicated websites:

- [Books to Scrape](https://books.toscrape.com/?utm_source=chatgpt.com)
- [Quotes to Scrape](https://quotes.toscrape.com/?utm_source=chatgpt.com)

**Important:** Always respect website terms and conditions, privacy requirements, access restrictions and rate limits.

## **Interview definition**

**Web scraping is a technique used to automatically extract useful information from websites by sending HTTP requests, parsing HTML content, and storing the extracted data in a structured format for further processing or analysis.**
