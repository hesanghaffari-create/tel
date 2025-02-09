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
    data = {
        "records": [{"fields": {"Username": username, "Chat ID": chat_id}}]
    }
    print("Data being sent to Airtable:", data)
 response = requests.post(url, json=data, headers=headers)
    
    if response.status_code == 201:
        print("Data successfully added to Airtable")
    else:
        print("Error adding data:", response.status_code, response.text)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    chat_id = message.chat.id
    user_name = message.chat.first_name  # or message.chat.username if you prefer
    
    print("Received data - Username:", user_name, "Chat ID:", chat_id)  # Debug log

    add_to_airtable(user_name, chat_id)
    bot.send_message(chat_id, "Your chat ID has been saved!")


print("Bot is running...")
bot.polling()
