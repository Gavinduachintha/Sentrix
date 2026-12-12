import requests
import os
from dotenv import load_dotenv
from pathlib import Path
from agent.bedrock import generate_response

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env", override=True)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
if not TOKEN:
    raise RuntimeError("TELEGRAM_BOT_TOKEN not found in environment variables.")
if not CHAT_ID:
    raise RuntimeError("TELEGRAM_CHAT_ID not found in environment variables.")


URL = f"https://api.telegram.org/bot{TOKEN}"

def send_telegram_message(message):
    try:
        payload = {
            "chat_id": CHAT_ID,
            "text": message,
            "parse_mode": "HTML",
            "disable_notification": True
        }
        response = requests.post(f"{URL}/sendMessage", json=payload)
        if response.status_code == 200:
            print("Message sent successfully.")
        else:
            print(f"Error sending message: {response.status_code}")
    except Exception as e:
        print(f"Exception occurred while sending message: {e}")
        send_telegram_message(f"Exception occurred while sending message: {e}")


def get_telegram_updates():
    try:
        response = requests.get(f"{URL}/getUpdates")

        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error fetching updates: {response.status_code}")
            return None
    except Exception as e:
        print(f"Exception occurred while fetching updates: {e}")
        return None

def handle_requests(user_message):
    send_telegram_message("Sentrix is thinking...")
    response = generate_response(user_message)
    send_telegram_message(response)
