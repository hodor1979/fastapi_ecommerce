# fastapi_ecommerce
 A FastAPI training course from Stepik

<p align="center">
  <img src="https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png" width="180" alt="FastAPI Logo">
</p>
<h1 align="center">FastAPI E‑Commerce API</h1>
<p align="center">
  Асинхронный интернет‑магазин на FastAPI с PostgreSQL, SQLAlchemy, Alembic и JWT‑авторизацией.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-0.110+-009688?logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/PostgreSQL-15+-336791?logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Uvicorn-ASGI%20Server-ff6f00?logo=uvicorn&logoColor=white" alt="Uvicorn">
  <img src="https://img.shields.io/badge/Alembic-Migrations-005f87?logo=alembic&logoColor=white" alt="Alembic">
  <img src="https://img.shields.io/badge/Pydantic-v2-0e8a16?logo=pydantic&logoColor=white" alt="Pydantic">
  <img src="https://img.shields.io/badge/SQLAlchemy-Async-cc0000?logo=sqlalchemy&logoColor=white" alt="Async SQLAlchemy">
</p>


📦 FastAPI E‑Commerce API
Небольшой учебный интернет‑магазин, реализованный на FastAPI, с поддержкой пользователей, товаров, категорий и отзывов.
Проект использует асинхронный SQLAlchemy, PostgreSQL, Alembic и JWT‑авторизацию.



🚀 Возможности API
Регистрация и авторизация пользователей

Роли: buyer, seller

Управление товарами (создание, редактирование, удаление)
Управление категориями
Оставление отзывов на товары
Логическое удаление записей
Асинхронная работа с БД
Автоматический сидинг тестовых данных

## ✨ Features

<p align="center">

  <img src="https://img.shields.io/badge/Async-100%25-0d9488?logo=fastapi&logoColor=white" height="28" alt="Async">
  <span>— Полностью асинхронный стек (FastAPI + SQLAlchemy async)</span>
  <br><br>

  <img src="https://img.shields.io/badge/Auth-JWT%20OAuth2-blue?logo=jsonwebtokens&logoColor=white" height="28" alt="JWT Auth">
  <span>— Авторизация через JWT (OAuth2 Password Flow)</span>
  <br><br>

  <img src="https://img.shields.io/badge/Users-Buyers%20%2F%20Sellers-8b5cf6?logo=python&logoColor=white" height="28" alt="User Roles">
  <span>— Роли пользователей: покупатели и продавцы</span>
  <br><br>

  <img src="https://img.shields.io/badge/Products-CRUD-ef4444?logo=fastapi&logoColor=white" height="28" alt="Products CRUD">
  <span>— Управление товарами (создание, редактирование, удаление)</span>
  <br><br>

  <img src="https://img.shields.io/badge/Categories-Management-f59e0b?logo=python&logoColor=white" height="28" alt="Categories">
  <span>— Категории товаров</span>

📁 Структура проекта
Код
fastapi_ecommerce/
│
├── app/
│   ├── main.py
│   ├── seeding.py
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── auth.py
│   ├── db_depends.py
│   └── ...
│
├── alembic/
├── .gitignore
├── README.md
└── requirements.txt
▶️ Запуск проекта
1. Установить зависимости
bash
pip install -r requirements.txt
2. Настроить переменные окружения
Создай файл .env:

Код
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/dbname
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
3. Применить миграции
bash
alembic upgrade head
4. Запустить сервер
bash
uvicorn app.main:app --reload
🌱 Сидинг базы данных
Скрипт автоматически:

очищает таблицы
создаёт 3 покупателей
создаёт 3 продавцов
создаёт 2 категории
создаёт по 4 товара в каждой
создаёт отзывы от каждого покупателя на каждый товар

Запуск:

bash
python -m app.seeding
или если сидинг вызывается из main.py:

bash
python app/main.py
📚 Документация API
После запуска:

Swagger UI: http://127.0.0.1:8000/docs
ReDoc: http://127.0.0.1:8000/redoc

🧪 Примеры запросов
Авторизация
json
POST /auth/login
{
  "email": "buyer1@example.com",
  "password": "1234"
}
Создание товара (seller)
json
POST /products/
{
  "name": "Laptop",
  "description": "Powerful device",
  "price": 1500,
  "category_id": 1
}
🤝 Контрибьюция
PR и предложения приветствуются.
Проект создан в учебных целях.