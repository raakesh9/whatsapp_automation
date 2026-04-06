import requests
from bs4 import BeautifulSoup
from enum import Enum


class ImmigrationSource(Enum):
    GENERAL = "general"
    USCIS = "uscis"


class ImmigrationTool:
    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/146.0.0.0 Safari/537.36"
        )
    }
    URLS = {
        ImmigrationSource.GENERAL: (
            "https://news.google.com/rss/search?q=immigration+news&hl=en-US&gl=US&ceid=US:en"
        ),
        ImmigrationSource.USCIS: (
            "https://news.google.com/rss/search?q=site:uscis.gov+OR+USCIS+immigration+update"
            "&hl=en-US&gl=US&ceid=US:en"
        ),
    }

    def __init__(self, source: ImmigrationSource = ImmigrationSource.GENERAL, count: int = 5):
        self.source = source
        self.count = count

    def get_news(self) -> list[str]:
        url = self.URLS[self.source]
        response = requests.get(url, headers=self.HEADERS, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "xml")

        headlines = []
        for item in soup.find_all("item")[: self.count]:
            title = item.find("title")
            if title:
                headlines.append(title.get_text(strip=True))

        return headlines or ["No immigration news found."]
