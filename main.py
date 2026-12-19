import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def is_youtube_url(url):
    hostname = urlparse(url).hostname

    if hostname is None:
        return False
    return (
        hostname == "youtube.com" 
        or hostname.endswith(".youtube.com")
        or hostname == "youtu.be"
    ) 

# test_urls = [
#     "https://www.youtube.com/watch?v=123",
#     "https://youtu.be/abc",
#     "https://m.youtube.com/watch?v=456",
#     "https://notyoutube.com/video",
#     "https://youtube.com.evil.example/video",
#     "https://www.google.com"
# ]
test_urls = [
    "not-a-url",
    "https:///watch?v=123",
    "https://"
]

for url in test_urls:
    print(url, "->", is_youtube_url(url))

# url = "https://example.com"
# test_url = "https://www.youtube.com/watch?v=123"


# response = requests.get(url)
# source = BeautifulSoup(response.text, 'lxml')
# parsed_url = urlparse(test_url)

# print(response.status_code)
# print(source.prettify())
# print(source.title.text)
# print(parsed_url)
#print(parsed_url.hostname)
