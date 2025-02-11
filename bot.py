import telebot
import requests

BOT_TOKEN = "8048312753:AAGt_LlfjHewHRhFTtnRKk2HDepiwY7tTJk"
AIRTABLE_API_KEY = "patLvKRlrFMBdvGeN.09b55852f1c8e7620327749e052c567029d26fb67ad4959b6e81d910e793985f"
BASE_ID = "apprpyyMra6VJytpz"
TABLE_NAME = "telegram"

bot = telebot.TeleBot(BOT_TOKEN)

def add_to_airtable(username, chat_id):
    url = f"https://api.airtable.com/v0/{BASE_ID}/{TABLE_NAME}"
    headers = {
        "Authorization": f"Bearer {AIRTABLE_API_KEY}",
        "Content-Type": "application/json"
    }

    username = str(username)
    chat_id = str(chat_id)

    data = {
        "records": [{"fields": {"Username": username, "Chat ID": chat_id}}]
    }
    print("Data being sent to Airtable:", data)
    requests.post(url, json=data, headers=headers)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    # Extract values from the message
    user_name = message.chat.first_name  # Or use message.chat.username if available
    chat_id = message.chat.id

    # Debug: Print types
    print("Type of user_name:", type(user_name))
    print("Type of chat_id:", type(chat_id))
    
    # Explicitly convert values to strings
    user_name = str(user_name) if user_name is not None else "Unknown"
    chat_id = str(chat_id) if chat_id is not None else "0"

    print("Received data - Username:", user_name, "Chat ID:", chat_id)  # Debug log

    add_to_airtable(user_name, chat_id)
    bot.send_message(chat_id, "Your chat ID has been saved!")



print("Bot is running...")
bot.polling()
