import requests
from bs4 import BeautifulSoup

url = "https://example.com"

response = requests.get(url)
source = BeautifulSoup(response.text, 'lxml')

print(response.status_code)
print(source.prettify())
print(source.title)
print(source.title.text)
