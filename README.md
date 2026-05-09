# WhatsApp Automation

This repository automates WhatsApp messaging using Selenium and provides helper tools for weather alerts, immigration news, and LinkedIn job alerts.

## Main files

- `web_scrape_weather_alert.py`
  - Provides wrapper functions to fetch weather alerts, immigration news, and LinkedIn job alerts.
  - Uses helper classes from `tools/__init__.py` and related modules.

- `whatsapp_bot.py`
  - Contains `WhatsAppBot`, which opens WhatsApp Web via Chrome and sends messages to a named group using Selenium.
  - Includes `WhatsAppCloudAPI` for sending individual messages through the WhatsApp Cloud API if you want an API-based option.

- `whatsapp_automation_test_selenium_bkp.py`
  - Example script that opens a WhatsApp group, generates a welcome message via an AI model, and sends job alert messages.
  - Designed to be a backup/test script demonstrating how to integrate the automation flow.

## Requirements

- Python 3.10+ recommended
- `undetected_chromedriver`
- `selenium`
- `requests`

## API keys

Set one of the following environment variables before running scripts that use AI models or external data tools:

- `OPENAI_API_KEY`
- `DEEPSEEK_API_KEY`

On Windows PowerShell:

```powershell
$env:OPENAI_API_KEY = "your_openai_api_key_here"
# or
$env:DEEPSEEK_API_KEY = "your_deepseek_api_key_here"
```

On macOS/Linux Bash:

```bash
export OPENAI_API_KEY="your_openai_api_key_here"
# or
export DEEPSEEK_API_KEY="your_deepseek_api_key_here"
```

## Running the test script

1. Ensure your WhatsApp profile directory is available in `whatsapp_profile/` or pass a custom `profile_dir`.
2. Verify the group name in `whatsapp_automation_test_selenium_bkp.py` matches an existing WhatsApp group.
3. Run the script:

```bash
python whatsapp_automation_test_selenium_bkp.py
```

4. The browser will stay open after sending messages so you can verify behavior.

