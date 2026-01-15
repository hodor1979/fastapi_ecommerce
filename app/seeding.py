import asyncio
from random import randint

from sqlalchemy import delete, text
from app.database import async_session_maker
from app.models import User as UserModel, Category as CategoryModel, Product as ProductModel, Review as ReviewModel
from app.auth import hash_password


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

async def seed_data():
    async with async_session_maker() as db:

        print("🧹 Очищаю базу данных...")

        # Удаляем в правильном порядке (учёт внешних ключей)
        await db.execute(text("""
            TRUNCATE TABLE reviews, products, categories, users 
            RESTART IDENTITY CASCADE
        """))

        await db.commit()
        print("✔ База очищена!")

        # --- USERS ---
        password_hash = hash_password("1234")

        buyers_data = [
            {"email": "buyer1@example.com", "role": "buyer"},
            {"email": "buyer2@example.com", "role": "buyer"},
            {"email": "buyer3@example.com", "role": "buyer"},
            {"email": "buyer4@example.com", "role": "buyer"},
            {"email": "buyer5@example.com", "role": "buyer"},
        ]

        sellers_data = [
            {"email": "seller1@example.com", "role": "seller"},
            {"email": "seller2@example.com", "role": "seller"},
            {"email": "seller3@example.com", "role": "seller"},
            {"email": "seller4@example.com", "role": "seller"},
            {"email": "seller5@example.com", "role": "seller"},
        ]

        sellers = []
        buyers = []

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



        # --- CATEGORIES ---
        categories_data = ["Smart_watches", "Clothes", "Laptops", "Smartphones"]

        categories = []

        for name in categories_data:
            category = CategoryModel(name=name)
            db.add(category)
            categories.append(category)

        await db.flush()  # получаем id категорий

        # --- PRODUCTS ---
        # --- PRODUCTS ---
        products_data = [
            ("iPhone 15 Pro Max", "Flagship smartphone with A17 Pro chip and titanium design", 105000, 5),
            ("iPhone 15 Pro", "Powerful smartphone with advanced camera system", 95000, 8),
            ("iPhone 15", "Standard model with Dynamic Island and USB-C", 75000, 12),
            ("iPhone 15 Plus", "Larger display with all-day battery life", 85000, 10),
            ("iPhone 14 Pro", "Pro model with A16 Bionic and Always-On display", 80000, 6),
            ("iPhone 14", "Reliable smartphone with dual camera system", 65000, 15),
            ("iPhone 14 Plus", "Big screen with great battery performance", 75000, 7),
            ("iPhone 13 Pro", "Pro-grade camera and A15 Bionic chip", 70000, 4),
            ("iPhone 13", "Balanced performance with vibrant display", 60000, 20),
            ("iPhone 13 Mini", "Compact design with powerful performance", 55000, 10),
            ("iPhone 12 Pro Max", "Large display with pro camera features", 65000, 3),
            ("iPhone 12", "Sleek design with 5G support", 50000, 18),
            ("iPhone 12 Mini", "Smallest iPhone with 5G and A14 chip", 45000, 12),
            ("iPhone SE (3rd Gen)", "Affordable iPhone with A15 Bionic", 40000, 25),
            ("iPhone 11", "Dual cameras and long battery life", 45000, 15),
            ("iPhone 11 Pro", "Triple camera system with Night mode", 55000, 5),
            ("iPhone XR", "Colorful design with Liquid Retina display", 35000, 20),
            ("iPhone XS Max", "Large OLED display with A12 Bionic", 40000, 8),
            ("iPhone XS", "Premium iPhone with dual cameras", 38000, 10),
            ("iPhone 8 Plus", "Classic design with wireless charging", 30000, 15),
        ]

        products = []

        # Категория "Smartphones" — это последняя в categories_data → индекс 3
        smartphones_category = categories[3]

        # Продавец по умолчанию — seller1 (можно поменять)
        default_seller = sellers[0]

        for name, description, price, stock in products_data:
            product = ProductModel(
                name=name,
                description=description,
                price=price,
                image_url="string",
                stock=stock,
                is_active=True,
                category_id=smartphones_category.id,
                seller_id=default_seller.id
            )
            db.add(product)
            products.append(product)

        await db.flush()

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

