import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, parse_qs, urljoin

def is_youtube_url(url):
    hostname = urlparse(url).hostname

    if hostname is None:
        return False
    return (
        hostname == "youtube.com" 
        or hostname.endswith(".youtube.com")
        or hostname == "youtu.be"
        or hostname == "youtube-nocookie.com"
        or hostname.endswith(".youtube-nocookie.com")
    ) 

def extract_youtube_links(soup, page_url):
    youtube_links = []

    for link in soup.find_all("a"):
        href = link.get("href")
        if href:
            full_url = urljoin(page_url, href)

            if is_youtube_url(full_url):
                youtube_links.append(full_url)

    return youtube_links

def extract_embedded_youtube_links(soup, page_url):
    youtube_links = []

    for iframe in soup.find_all("iframe"):
        src = iframe.get("src")
        if src:
            full_url = urljoin(page_url, src)

            if is_youtube_url(full_url):
                youtube_links.append(full_url)

    return youtube_links

def extract_video_id(url):
    parsed_url = urlparse(url)
    hostname = parsed_url.hostname

    if hostname == "youtu.be":
        return parsed_url.path.split("/")[-1]

    elif hostname and (
        hostname == "youtube.com" 
        or hostname.endswith(".youtube.com")
        or hostname == "youtube-nocookie.com"
        or hostname.endswith(".youtube-nocookie.com")
    ):
        if parsed_url.path == "/watch":
            query_params = parse_qs(parsed_url.query)
            return query_params.get("v", [None])[0]

        elif parsed_url.path.startswith("/embed/"):
            return parsed_url.path.split("/")[-1]

    return None

def extract_all_youtube_links(soup, page_url):
    youtube_links = []
    seen_video_ids = set()

    links = extract_youtube_links(soup, page_url)
    embedded_links = extract_embedded_youtube_links(soup, page_url)

    for url in [page_url] + links + embedded_links:
        video_id = extract_video_id(url)

        if video_id and video_id not in seen_video_ids:
            youtube_links.append(url)
            seen_video_ids.add(video_id)

    return youtube_links

def fetch_page(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text, response.url
    except requests.exceptions.ConnectionError:
        return None
    except requests.exceptions.Timeout:
        return None
    except requests.exceptions.RequestException:
        return None

def main():
    while True:
        url = input("Enter webpage URL: ").strip()
        result = fetch_page(url)
        if result:
            html, final_url = result
            break
        else:
            print("Failed to fetch the webpage. Please try again.") 

    soup = BeautifulSoup(html, "lxml")
    youtube_links = extract_all_youtube_links(soup, final_url)
    if youtube_links:
        print(f"Youtube links found in the webpage {final_url}:")
        for link in youtube_links:
            print(link)
    else:
        print(f"No Youtube links found in the webpage {final_url}.")

if __name__ == "__main__":
    main()
