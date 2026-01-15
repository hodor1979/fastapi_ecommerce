import asyncio

from sqlalchemy import delete, text
from app.database import async_session_maker

async def truncate_db():
    async with async_session_maker() as db:

        print("🧹 Очищаю базу данных...")

        # Удаляем в правильном порядке (учёт внешних ключей)
        await db.execute(text("""
            TRUNCATE TABLE reviews, products, categories, users 
            RESTART IDENTITY CASCADE
        """))

        await db.commit()
        print("✔ База очищена!")

asyncio.run(truncate_db())