import sys
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from dotenv import load_dotenv

# Підключення до бази даних
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from database.db_manager import init_db, add_product

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    # Твоє нове посилання тут
    new_shop_url = "https://my-store-two-neon.vercel.app/" 
    
    markup = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Відкрити мій магазин", web_app=WebAppInfo(url=new_shop_url))]
    ])
    await message.answer("Магазин готовий! Натисни кнопку нижче:", reply_markup=markup)

@dp.message(Command("add"))
async def cmd_add(message: types.Message):
    args = message.text.split()
    if len(args) < 3:
        await message.answer("Використання: /add Назва Ціна")
        return
    try:
        await add_product(args[1], float(args[2]))
        await message.answer(f"✅ Товар '{args[1]}' додано!")
    except Exception as e:
        await message.answer(f"Помилка: {e}")

async def main():
    await init_db()
    print("Бот запущений!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())