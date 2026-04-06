from whatsapp_bot import WhatsAppBot
from ai_models import OpenAIModel
from web_scrape_weather_alert import get_weather_alerts, get_immigration_news, get_linkedin_job_alerts
from tools import ImmigrationSource, JobLocation

def main():
    bot = WhatsAppBot(group_name="LinkedIn Alerts")
    bot.open_group()

    # Message 1: GPT welcome
    gpt = OpenAIModel()
    welcome = gpt.get_response(
        f"Write a short (about 15 words), friendly welcome message for a WhatsApp group called 'Test WhatsApp' for the SRM community."
    )
    print(f"Sending welcome: {welcome}")
    # bot.send_message(welcome)

    # Message 2: Weather update
    # weather_lines = get_weather_alerts()
    # weather_msg = "🌤 *Weather Update*\n" + "\n".join(weather_lines)
    # print(f"Sending weather: {weather_msg}")
    # bot.send_message(weather_msg)

    # Message 3: Immigration news (USCIS)
    # imm_lines = get_immigration_news(ImmigrationSource.USCIS)
    # imm_msg = "🛂 *Immigration News*\n" + "\n".join(f"• {h}" for h in imm_lines)
    # print(f"Sending immigration news: {imm_msg}")
    # bot.send_message(imm_msg)

    # Messages 4-7: LinkedIn jobs — 2 roles x 2 cities = 4 messages
    for location in [JobLocation.CHICAGO, JobLocation.NEW_YORK]:
        jobs = get_linkedin_job_alerts(location, count=2)
        for role, listings in jobs.items():
            job_msg = f"*{role} Jobs - {location.value}*\n" + "\n".join(f"• {j}" for j in listings)
            print(f"Sending: {job_msg}")
            bot.send_message(job_msg)

    print("All messages sent. Browser staying open — press Ctrl+C to exit.")
    input()


if __name__ == "__main__":
    main()
