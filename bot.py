import telebot
import time
import threading
import random
import os
from datetime import datetime
from flask import Flask

TOKEN = "8750532567:AAHcKw9Pg9IeDnfVbEUFKDuKa0x173sRuHk"
CHANNEL_ID = "@Ggrow_A_Garden2"

bot = telebot.TeleBot(TOKEN)

# ================== Keep-alive сервер для Render ==================
app = Flask(__name__)

@app.route('/')
def home():
    return "Бот GAG2 работает! 🌱"

@app.route('/health')
def health():
    return "OK", 200

# ================== Рестоки ==================
def get_restock_post():
    good_plants = ["Golden Rose", "Diamond Carrot", "Mystic Mushroom", "Starlight Berry", "Rainbow Tomato", "Crystal Pumpkin", "Nightshade"]
    plant = random.choice(good_plants)
    minutes = random.randint(1, 9)
    return f"""🛒 <b>НОВЫЙ РЕСТОК В МАГАЗИНЕ!</b> 🛒

🌟 Выпало: <b>{plant}</b> (\~{minutes} мин назад)

Проверяй магазин прямо сейчас!

#Ресток #МагазинGAG2"""

def auto_poster():
    while True:
        try:
            bot.send_message(CHANNEL_ID, get_restock_post(), parse_mode='HTML')
            print(f"[{datetime.now().strftime('%H:%M')}] Ресток отправлен")
        except Exception as e:
            print(f"Ошибка: {e}")
        time.sleep(random.randint(300, 480))  # 5-8 минут

if __name__ == "__main__":
    print("🌱 Бот запущен на Render!")
    
    # Запускаем автопостинг
    thread = threading.Thread(target=auto_poster, daemon=True)
    thread.start()
    
    # Запускаем веб-сервер для Render
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
