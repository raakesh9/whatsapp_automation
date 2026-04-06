from tools import WeatherTool, ImmigrationTool, ImmigrationSource, LinkedInTool, JobLocation

WEATHER_API_KEY = "8dec9730999444ffa07144637262803"
WEATHER_LOCATION = "New York"

FOOTBALL_API_KEY = "fd9732c68b3c4fa38a6a4033a07d6414"


def get_weather_alerts(location: str = WEATHER_LOCATION) -> list[str]:
    return WeatherTool(api_key=WEATHER_API_KEY, location=location).get_alerts()


def get_immigration_news(source: ImmigrationSource = ImmigrationSource.GENERAL) -> list[str]:
    return ImmigrationTool(source=source).get_news()


def get_linkedin_job_alerts(location: JobLocation = JobLocation.CHICAGO, count: int = 5) -> dict[str, list[str]]:
    return LinkedInTool(location=location, count=count).get_job_alerts()


if __name__ == "__main__":
    # print("=== Weather Alerts ===")
    # for line in get_weather_alerts():
    #     print(f"  {line}")

    # print("\n=== Immigration News (USCIS) ===")
    # for headline in get_immigration_news(ImmigrationSource.USCIS):
    #     print(f"  - {headline}")

    print("\n=== LinkedIn Jobs (Chicago) ===")
    jobs = get_linkedin_job_alerts(JobLocation.CHICAGO, count=2)
    for role, listings in jobs.items():
        print(f"  [{role}]")
        for j in listings:
            print(f"    - {j}")
