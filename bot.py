
import os
import requests
import telebot

BOT_TOKEN = os.getenv("BOT_TOKEN")
PR_API_KEY = os.getenv("PR_API_KEY")
BASE_URL = "https://api.pr.social/api/v1"

bot = telebot.TeleBot(BOT_TOKEN)

def pr_get(endpoint):
    response = requests.get(
        f"{BASE_URL}/{endpoint}",
        params={"api_token": PR_API_KEY},
        timeout=20
    )
    response.raise_for_status()
    return response.json()

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "Tongasoa! 🤖 PR.Social Bot\n\n"
        "/services - Hijery services\n"
        "/accounts - Hijery kaonty\n"
        "/limits - Hijery limites"
    )

@bot.message_handler(commands=["services"])
def services(message):
    try:
        data = pr_get("services")
        bot.reply_to(message, str(data)[:3500])
    except Exception:
        bot.reply_to(message, "Tsy afaka naka services. Jereo ny API key.")

@bot.message_handler(commands=["accounts"])
def accounts(message):
    try:
        data = pr_get("accounts")
        bot.reply_to(message, str(data)[:3500])
    except Exception:
        bot.reply_to(message, "Tsy afaka naka kaonty. Jereo ny API key.")

@bot.message_handler(commands=["limits"])
def limits(message):
    try:
        data = pr_get("accounts/limits")
        bot.reply_to(message, str(data)[:3500])
    except Exception:
        bot.reply_to(message, "Tsy afaka naka limites.")

bot.infinity_polling()
