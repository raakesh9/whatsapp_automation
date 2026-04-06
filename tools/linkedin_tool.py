import requests
from bs4 import BeautifulSoup
from enum import Enum


class JobLocation(Enum):
    CHICAGO = "Chicago"
    NEW_YORK = "New York"


class LinkedInTool:
    API_URL = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search"
    ROLES = ["Software Engineer", "Data Engineer"]
    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/146.0.0.0 Safari/537.36"
        )
    }

    def __init__(self, location: JobLocation = JobLocation.CHICAGO, count: int = 5):
        self.location = location
        self.count = count

    def _fetch_jobs(self, role: str) -> list[str]:
        params = {
            "keywords": role,
            "location": self.location.value,
            "start": 0,
            "f_TPR": "r86400",   # past 24 hours
        }
        response = requests.get(self.API_URL, headers=self.HEADERS, params=params, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        jobs = []
        seen = set()
        for li in soup.find_all("li"):
            title = li.find("h3")
            company = li.find("h4")
            link_tag = li.find("a", class_="base-card__full-link")
            date_tag = li.find("time")
            if not title or not company:
                continue
            title_text = title.get_text(strip=True)
            company_text = company.get_text(strip=True)
            key = (title_text, company_text)
            if key in seen:
                continue
            seen.add(key)
            href = link_tag["href"].split("?")[0] if link_tag else ""
            posted = date_tag.get_text(strip=True) if date_tag else ""
            jobs.append(f"{title_text} @ {company_text} ({posted})\n  {href}")
            if len(jobs) >= self.count:
                break

        return jobs or [f"No {role} jobs found in {self.location.value}."]

    def get_job_alerts(self) -> dict[str, list[str]]:
        return {role: self._fetch_jobs(role) for role in self.ROLES}
