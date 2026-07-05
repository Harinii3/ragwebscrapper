import requests
from bs4 import BeautifulSoup

def scrape_website(url):

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/137.0 Safari/537.36"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise Exception(f"Failed to fetch webpage. Status Code: {response.status_code}")

    soup = BeautifulSoup(response.text, "html.parser")

    paragraphs = soup.find_all("p")

    all_text = ""

    for paragraph in paragraphs:
        all_text += paragraph.get_text() + "\n"

    return all_text