import asyncio
from random import randint

from sqlalchemy import delete
from app.database import async_session_maker
from app.models import User as UserModel, Category as CategoryModel, Product as ProductModel, Review as ReviewModel
from app.auth import hash_password


async def seed_data():
    async with async_session_maker() as db:

        print("🧹 Очищаю базу данных...")

        # Удаляем в правильном порядке (учёт внешних ключей)
        await db.execute(delete(ReviewModel))
        await db.execute(delete(ProductModel))
        await db.execute(delete(CategoryModel))
        await db.execute(delete(UserModel))

        await db.commit()
        print("✔ База очищена!")

        # --- USERS ---
        password_hash = hash_password("1234")

        buyers_data = [
            {"email": "buyer1@example.com", "role": "buyer"},
            {"email": "buyer2@example.com", "role": "buyer"},
            {"email": "buyer3@example.com", "role": "buyer"},
        ]

        sellers_data = [
            {"email": "seller1@example.com", "role": "seller"},
            {"email": "seller2@example.com", "role": "seller"},
            {"email": "seller3@example.com", "role": "seller"},
        ]

        buyers = []
        sellers = []

        # Создание покупателей
        for data in buyers_data:
            user = UserModel(
                email=data["email"],
                hashed_password=password_hash,
                role=data["role"],
                is_active=True
            )
            db.add(user)
            buyers.append(user)

        # Создание продавцов
        for data in sellers_data:
            user = UserModel(
                email=data["email"],
                hashed_password=password_hash,
                role=data["role"],
                is_active=True
            )
            db.add(user)
            sellers.append(user)

        # --- CATEGORIES ---
        categories_data = ["Electronics", "Clothes"]
        categories = []

        for name in categories_data:
            category = CategoryModel(name=name)
            db.add(category)
            categories.append(category)

        await db.flush()  # получаем id категорий

        # --- PRODUCTS ---
        products = []

        for i, category in enumerate(categories):
            for j in range(4):
                product = ProductModel(
                    name=f"Product_{i+1}_{j+1}",
                    description="Test product",
                    price=100 + j * 10,
                    seller_id=sellers[j % len(sellers)].id,
                    category_id=category.id,
                    stock=randint(5, 20)  # ← добавили
                )
                db.add(product)
                products.append(product)

        await db.flush()  # получаем id товаров

        # --- REVIEWS ---
        for product in products:
            for buyer in buyers:
                review = ReviewModel(
                    product_id=product.id,
                    user_id=buyer.id,
                    grade=randint(3, 5),
                    comment=f"Review from {buyer.email} for {product.name}",
                )
                db.add(review)

        await db.commit()
        print("🎉 Seeding completed!")
