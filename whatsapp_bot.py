import os
import time
import requests
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class WhatsAppBot:
    def __init__(self, group_name: str, profile_dir: str = None, version_main: int = 146):
        self.group_name = group_name
        self.profile_dir = profile_dir or os.path.abspath("whatsapp_profile")

        options = uc.ChromeOptions()
        options.add_argument(f"--user-data-dir={self.profile_dir}")
        options.add_argument("--window-size=1920,1080")

        self.driver = uc.Chrome(options=options, version_main=version_main)
        self.driver.get("https://web.whatsapp.com")

    def _get_search_box(self):
        selectors = [
            'input[data-tab="3"]',
            'input[role="textbox"][placeholder="Search or start a new chat"]',
            'div[data-testid="chat-list-search"] div[contenteditable="true"]',
            'div[contenteditable="true"][data-tab="3"]',
            'div[contenteditable="true"][role="textbox"]',
            "p.selectable-text.copyable-text",
        ]
        last_error = None
        for selector in selectors:
            try:
                return WebDriverWait(self.driver, 20).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                )
            except Exception as exc:
                last_error = exc
                continue
        raise RuntimeError("Unable to locate WhatsApp search box; update selectors") from last_error

    def _get_chat_composer(self):
        selectors = [
            'footer div.copyable-area div[contenteditable="true"]',
            'footer div[contenteditable="true"][role="textbox"]',
            'div[contenteditable="true"][data-tab="10"]',
            'div[contenteditable="true"][data-tab="9"]',
            'div[contenteditable="true"][data-tab="8"]',
            'div[contenteditable="true"][data-tab="6"]',
        ]
        last_error = None
        for selector in selectors:
            try:
                return WebDriverWait(self.driver, 15).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                )
            except Exception as exc:
                last_error = exc
                continue
        raise RuntimeError("Unable to locate chat composer; update selectors") from last_error

    def open_group(self):
        print("Waiting for WhatsApp Web...")
        search_box = self._get_search_box()

        print(f"Searching for group: {self.group_name}")
        search_box.click()
        search_box.send_keys(self.group_name)
        time.sleep(2)

        print(f"Clicking on group: {self.group_name}")
        chat_item = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, f'//span[@title="{self.group_name}"]')
            )
        )
        chat_item.click()
        time.sleep(2)

    def send_message(self, message: str):
        print("Waiting 10 seconds before sending next message...")
        time.sleep(10)
        composer = self._get_chat_composer()
        composer.click()
        composer.send_keys(message)
        time.sleep(1)
        composer.send_keys(Keys.ENTER)
        time.sleep(2)

    def quit(self):
        self.driver.quit()


class WhatsAppCloudAPI:
    """
    Sends messages via the WhatsApp Cloud API (Meta).

    NOTE: The Cloud API supports sending to individual phone numbers only.
    Sending to groups is NOT supported by the standard Cloud API — use
    WhatsAppBot (Selenium) for group messaging instead.

    Prerequisites:
      - A Meta developer app with WhatsApp product enabled
      - A verified phone number registered in the app
      - phone_number_id: the ID of your sender phone number
      - access_token: your temporary or permanent access token
    """

    API_URL = "https://graph.facebook.com/v19.0/{phone_number_id}/messages"

    def __init__(self, phone_number_id: str, access_token: str):
        self.phone_number_id = phone_number_id
        self.access_token = access_token
        self.headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
        }

    def send_message(self, to: str, message: str) -> dict:
        """
        Send a text message to a phone number.

        Args:
            to: Recipient phone number in E.164 format (e.g. "+12125550100")
            message: Plain text message body

        Returns:
            Parsed JSON response from the API
        """
        url = self.API_URL.format(phone_number_id=self.phone_number_id)
        payload = {
            "messaging_product": "whatsapp",
            "to": to,
            "type": "text",
            "text": {"body": message},
        }
        response = requests.post(url, headers=self.headers, json=payload, timeout=10)
        response.raise_for_status()
        return response.json()
