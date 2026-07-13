import aiosqlite
import os

# Отримуємо шлях до папки, де лежить цей файл (db_manager.py)
# Це гарантує, що бот знайде базу даних незалежно від того, з якої папки ви його запускаєте
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'market.db')

async def init_db():
    # Використовуємо змінну DB_PATH для підключення
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT
            )
        ''')
        await db.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                price REAL,
                seller_id INTEGER
            )
        ''')
        await db.commit()

async def add_product(name, price):
    # Використовуємо змінну DB_PATH для підключення
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("INSERT INTO products (name, price) VALUES (?, ?)", (name, price))
        await db.commit()