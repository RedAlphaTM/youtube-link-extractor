import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, parse_qs

def is_youtube_url(url):
    hostname = urlparse(url).hostname

    if hostname is None:
        return False
    return (
        hostname == "youtube.com" 
        or hostname.endswith(".youtube.com")
        or hostname == "youtu.be"
    ) 

def extract_youtube_links(soup):
    youtube_links = []

    for link in soup.find_all("a"):
        href = link.get("href")

        if href and is_youtube_url(href):
            youtube_links.append(href)

    return youtube_links

def extract_embedded_youtube_links(soup):
    youtube_links = []

    for iframe in soup.find_all("iframe"):
        src = iframe.get("src")

        if src and is_youtube_url(src):
            youtube_links.append(src)

    return youtube_links

def extract_all_youtube_links(soup):
    youtube_links = []
    seen_links = set()

    links = extract_youtube_links(soup)
    embedded_links = extract_embedded_youtube_links(soup)

    for url in links + embedded_links:
        if url not in seen_links:
            youtube_links.append(url)
            seen_links.add(url)

    return youtube_links

def extract_video_id(url):
    parsed_url = urlparse(url)

    if parsed_url.hostname == "youtu.be":
        return parsed_url.path.split("/")[-1]

    elif parsed_url.hostname in ("youtube.com", "www.youtube.com"):
        if parsed_url.path == "/watch":
            query_params = parse_qs(parsed_url.query)
            return query_params.get("v", [None])[0]

        elif parsed_url.path.startswith("/embed/"):
            return parsed_url.path.split("/")[-1]

    return None
