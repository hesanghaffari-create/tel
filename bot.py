import telebot
import requests
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

# Bot and Airtable Configuration
BOT_TOKEN = "8048312753:AAGt_LlfjHewHRhFTtnRKk2HDepiwY7tTJk"
AIRTABLE_API_KEY = "patLvKRlrFMBdvGeN.09b55852f1c8e7620327749e052c567029d26fb67ad4959b6e81d910e793985f"
BASE_ID = "apprpyyMra6VJytpz"
TABLE_NAME = "telegram"

bot = telebot.TeleBot(BOT_TOKEN)

# Function to Add Data to Airtable
def add_to_airtable(username, chat_id, phone_number):
    url = f"https://api.airtable.com/v0/{BASE_ID}/{TABLE_NAME}"
    headers = {
        "Authorization": f"Bearer {AIRTABLE_API_KEY}",
        "Content-Type": "application/json"
    }

    # Convert values to strings to avoid type issues
    username = str(username) if username else "Unknown"
    chat_id = str(chat_id) if chat_id else "0"
    phone_number = str(phone_number) if phone_number else "Not Shared"

    # Airtable data format
    data = {
        "records": [{
            "fields": {
                "Username": username,
                "Chat ID": chat_id,
                "Phone Number": phone_number  # New column for phone numbers
            }
        }]
    }

    print("Data being sent to Airtable:", data)  # Debugging
    response = requests.post(url, json=data, headers=headers)
    print("Airtable Response:", response.json())  # Debugging

# Start Command Handler
@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_name = message.chat.first_name  # Get first name as username
    chat_id = message.chat.id

    print(f"Received Data - Username: {user_name}, Chat ID: {chat_id}")  # Debug log

    # Ask for the phone number using a button
    keyboard = ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    phone_button = KeyboardButton("🔥", request_contact=True)
    keyboard.add(phone_button)

    bot.send_message(chat_id, "اگه میخوای از همه چی مطلع باشی از جمله تخفیفای جذاب روی دکمه آتیش کلیک کن.", reply_markup=keyboard)

# Phone Number Handler
@bot.message_handler(content_types=['contact'])
def receive_contact(message):
    phone_number = message.contact.phone_number
    chat_id = message.chat.id
    user_name = message.chat.first_name  # Use first name as username

    print(f"Received Phone Number: {phone_number} for Chat ID: {chat_id}")  # Debug log

    # Store all data in Airtable in the same row
    add_to_airtable(user_name, chat_id, phone_number)

    bot.send_message(chat_id, " از این به بعد تو تلگرام هم باهات در ارتباطیم!😉 برو که رفتیم...")

print("Bot is running...")
bot.polling()

