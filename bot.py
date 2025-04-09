import telebot
import requests
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

# Bot, Airtable, and WebEngage Configuration
BOT_TOKEN = "8048312753:AAGt_LlfjHewHRhFTtnRKk2HDepiwY7tTJk"
AIRTABLE_API_KEY = "patLvKRlrFMBdvGeN.09b55852f1c8e7620327749e052c567029d26fb67ad4959b6e81d910e793985f"
BASE_ID = "apprpyyMra6VJytpz"
TABLE_NAME = "telegram"

WEBENGAGE_API_URL = "https://api.webengage.com/v1/accounts/311c6067/users"
WEBENGAGE_API_TOKEN = "db807439-d051-49ed-b053-37aedd6d4349"

bot = telebot.TeleBot(BOT_TOKEN)

# Normalize phone number to last 10 digits
def normalize_phone(phone):
    return phone[-10:] if phone else "0000000000"

# Send data to WebEngage
def send_to_webengage(phone_number, chat_id):
    normalized_phone = normalize_phone(phone_number)
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {WEBENGAGE_API_TOKEN}"
    }

    data = {
        "userId": normalized_phone,
        "attributes": {
            "chatID": str(chat_id)
        }
    }

    response = requests.post(WEBENGAGE_API_URL, json=data, headers=headers)
    print("WebEngage Response:", response.status_code, response.text)

# Add user info to Airtable
def add_to_airtable(username, chat_id, phone_number):
    url = f"https://api.airtable.com/v0/{BASE_ID}/{TABLE_NAME}"
    headers = {
        "Authorization": f"Bearer {AIRTABLE_API_KEY}",
        "Content-Type": "application/json"
    }

    username = str(username) if username else "Unknown"
    chat_id = str(chat_id) if chat_id else "0"
    phone_number = str(phone_number) if phone_number else "Not Shared"

    data = {
        "records": [{
            "fields": {
                "Username": username,
                "Chat ID": chat_id,
                "Phone Number": phone_number
            }
        }]
    }

    print("Data being sent to Airtable:", data)
    response = requests.post(url, json=data, headers=headers)
    print("Airtable Response:", response.json())

# /start command - asks for phone number
@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_name = message.chat.first_name
    chat_id = message.chat.id

    print(f"Received Data - Username: {user_name}, Chat ID: {chat_id}")

    keyboard = ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    phone_button = KeyboardButton("🔥", request_contact=True)
    keyboard.add(phone_button)

    bot.send_message(chat_id, "اگه میخوای از همه چی مطلع باشی از جمله تخفیفای جذاب روی دکمه آتیش کلیک کن.", reply_markup=keyboard)

# Handle contact info (phone number)
@bot.message_handler(content_types=['contact'])
def receive_contact(message):
    phone_number = message.contact.phone_number
    chat_id = message.chat.id
    user_name = message.chat.first_name

    print(f"Received Phone Number: {phone_number} for Chat ID: {chat_id}")

    # Save to Airtable
    add_to_airtable(user_name, chat_id, phone_number)

    # Save to WebEngage
    send_to_webengage(phone_number, chat_id)

    bot.send_message(chat_id, "از این به بعد تو تلگرام هم باهات در ارتباطیم!😉 برو که رفتیم...")

print("Bot is running...")
bot.polling()
