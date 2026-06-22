import requests
from bs4 import BeautifulSoup

def scrape_blog(url):

    headers = {"User-Agent": "Mozilla/5.0"}

    r = requests.get(url, headers=headers, timeout=20)
    r.raise_for_status()

    soup = BeautifulSoup(r.text, "html.parser")

    title = soup.title.text if soup.title else "No Title"

    content = " ".join([p.get_text() for p in soup.find_all("p")])

    return {
        "title": title,
        "content": content
    }