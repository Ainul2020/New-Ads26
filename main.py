import os
import telebot
from flask import Flask, request

TOKEN = "8273477552:AAGdSfAB5sg-yqOtlDhTP8ujm0bblaquUto"
WEB_APP_URL = "https://script.google.com/macros/s/AKfycbxjKaxUNzSa4bm4enl1pgHulUdBb_qESACnyDs2AL09eZ7d0M0p90hjzutfhKFKbDD18A/exec"

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@bot.message_handler(commands=['start'])
def start(message):
    markup = telebot.types.InlineKeyboardMarkup()
    markup.add(telebot.types.InlineKeyboardButton(text="🚀 Open Web App", url=WEB_APP_URL))
    bot.send_message(message.chat.id, "স্বাগতম! নিচের বাটনে ক্লিক করুন:", reply_markup=markup)

@app.route('/' + TOKEN, methods=['POST'])
def getMessage():
    bot.process_new_updates([telebot.types.Update.de_json(request.stream.read().decode("utf-8"))])
    return "!", 200

@app.route("/")
def webhook():
    return "Bot is Running!", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get('PORT', 5000)))