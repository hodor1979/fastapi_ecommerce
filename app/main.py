from fastapi import FastAPI
import asyncio

from app.routers import categories, products, users, reviews, cart
from app.seeding import seed_data   # ← импорт сидера


# Создаём приложение FastAPI
app = FastAPI(
    title="FastAPI Интернет-магазин",
    version="0.1.0",
)


@app.on_event("startup")
async def startup_event():
    print("🚀 API запущен!")
    await seed_data()  # ← запуск сидера
    print("📌 Swagger UI: http://127.0.0.1:8000/docs")
    print("📌 ReDoc:      http://127.0.0.1:8000/redoc")


# Подключаем маршруты
app.include_router(categories.router)
app.include_router(products.router)
app.include_router(users.router)
app.include_router(reviews.router)
app.include_router(cart.router)


# Корневой эндпоинт
@app.get("/")
async def root():
    """
    Корневой маршрут, подтверждающий, что API работает.
    """
    return {"message": "Добро пожаловать в API интернет-магазина!"}
#
#
# # -----------------------------
# # 🚀 Запуск сидера при старте файла
# # -----------------------------
# if __name__ == "__main__":
#     asyncio.run(seed_data())
