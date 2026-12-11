import os
from pathlib import Path
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from notifications.telegram import send_telegram_message
from agent.bedrock import generate_response


BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env", override=True)

load_dotenv()

WEBHOOK_SECRET = os.getenv("TELEGRAM_WEBHOOK_SECRET")   
CHAT_ID = os.getenv("CHAT_ID")

app = Flask(__name__)


@app.route('/telegram_webhook', methods=['POST'])
def telegram_webhook():
    secret = request.headers.get('X-Telegram-Bot-Api-Secret-Token')
    if not secret:
        return jsonify({"error": "Missing secret token"}), 400
    if secret != WEBHOOK_SECRET:
        return jsonify({"error": "Unauthorized"}), 401
    update = request.get_json(silent=True) or {}
    message = update.get('message', {})
    chat_id = message.get('chat', {}).get('id')

    if chat_id != int(CHAT_ID):
        return jsonify({"error": "Unauthorized chat ID"}), 403

    user_message = message.get('text', '')
    if not user_message:
        return jsonify({"error": "No message text provided"}), 400

    response = generate_response(user_message)

    send_telegram_message(chat_id, response)
    return jsonify({"ok": True}), 200