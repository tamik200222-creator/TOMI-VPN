
import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
API = f"https://api.telegram.org/bot{TOKEN}"

def send_message(chat_id, text, keyboard=None):
    data = {
        "chat_id": chat_id,
        "text": text
    }
    if keyboard:
        data["reply_markup"] = keyboard
    requests.post(f"{API}/sendMessage", json=data)

@app.route("/", methods=["GET"])
def home():
    return "TOMI VPN is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    update = request.json

    if "message" in update:
        message = update["message"]
        chat_id = message["chat"]["id"]
        text = message.get("text", "")

        if text == "/start":
            keyboard = {
                "inline_keyboard": [
                    [{"text": "Тарифы VPN", "callback_data": "tariffs"}],
                    [{"text": "Поддержка", "callback_data": "support"}]
                ]
            }
            send_message(
                chat_id,
                "Добро пожаловать в TOMI VPN!\n\nБыстрый и надёжный VPN.",
                keyboard
            )

    if "callback_query" in update:
        query = update["callback_query"]
        chat_id = query["message"]["chat"]["id"]
        data = query["data"]

        requests.post(
            f"{API}/answerCallbackQuery",
            json={"callback_query_id": query["id"]}
        )

        if data == "tariffs":
            send_message(
                chat_id,
                "Тарифы TOMI VPN\n\nСкоро здесь появятся наши предложения."
            )
        elif data == "support":
            send_message(chat_id, "По вопросам работы VPN напишите в поддержку.")

    return "OK"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
