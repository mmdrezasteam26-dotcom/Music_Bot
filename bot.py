import telebot
from config import BOT_TOKEN
from flask import Flask, request

bot = telebot.TeleBot(BOT_TOKEN)

app = Flask(__name__)

@app.route(f"/{BOT_TOKEN}", methods=["POST"])
def webhook():
    update = telebot.types.Update.de_json(request.data.decode("utf-8"))
    bot.process_new_updates([update])
    

    bot.set_webhook(url=f"{YOUR_DOMAIN}/{BOT_TOKEN}")

    return "OK", 200

app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))