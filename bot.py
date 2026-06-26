import yfinance as yf
import time
import os
from telegram import Bot

TOKEN = os.getenv("AAGSVkWF0a4sRPJYmP7t5we8CVOsizq3rPs")
CHAT_ID = os.getenv("8928685448")

symbol = "ATYR"

bot = Bot(token=TOKEN)

def get_data():
    stock = yf.Ticker(symbol)
    data = stock.history(period="5d", interval="1d")
    price = data["Close"].iloc[-1]
    volume_today = data["Volume"].iloc[-1]
    avg_volume = data["Volume"].mean()
    return price, volume_today, avg_volume

def send(msg):
    bot.send_message(chat_id=CHAT_ID, text=msg)

print("Bot ATYR iniciado...")

while True:
    try:
        price, vol, avg_vol = get_data()

        print(f"Preço: {price:.2f} | Volume: {vol}")

        if price > 0.60:
            send(f"🚀 ATYR breakout! Preço = {price:.2f}$")

        if price < 0.45:
            send(f"⚠️ ATYR queda! Preço = {price:.2f}$")

        if vol > (2 * avg_vol):
            send(f"🔥 Volume alto! {vol} vs média {int(avg_vol)}")

    except Exception as e:
        print("Erro:", e)

    time.sleep(300)
