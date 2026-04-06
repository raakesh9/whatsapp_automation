import requests


class WeatherTool:
    API_URL = "http://api.weatherapi.com/v1/forecast.json"
    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/146.0.0.0 Safari/537.36"
        )
    }

    def __init__(self, api_key: str, location: str = "New York"):
        self.api_key = api_key
        self.location = location

    def get_alerts(self) -> list[str]:
        params = {"key": self.api_key, "q": self.location, "alerts": "yes", "days": 1}
        response = requests.get(self.API_URL, params=params, headers=self.HEADERS, timeout=10)
        response.raise_for_status()
        data = response.json()

        results = []

        current = data.get("current", {})
        condition = current.get("condition", {}).get("text", "")
        temp_c = current.get("temp_c", "")
        results.append(f"Current weather in {self.location}: {condition}, {temp_c}°C")

        alerts = data.get("alerts", {}).get("alert", [])
        if alerts:
            for alert in alerts[:3]:
                results.append(f"ALERT: {alert.get('headline', alert.get('event', ''))}")
        else:
            results.append("No active weather alerts.")

        return results
