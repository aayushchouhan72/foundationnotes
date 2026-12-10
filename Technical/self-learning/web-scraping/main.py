import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/scroll?utm_source=chatgpt.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

heading = soup.get_text()

print(heading)