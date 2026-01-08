# Напишите здесь ваше решение.
# Напишите здесь ваше решение.
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from sqlalchemy import select, update, and_
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from app.schemas.ticket import TicketCreate, TicketSchema
from app.models.ticket import TicketModel
from app.models.user import UserModel

# Создаём маршрутизатор для проектов
router = APIRouter(
    # prefix="/messages",
    tags=["tickets"],
)


async def check_user(ticket):
    user_id = ticket.user_id
    stmt = select(UserModel).where(and_(UserModel.user_id = user_id, UserModel.is_active = True))
    result = await db.scalars(stmt)
    user = result.first()
    if not user:
        raise HTTPException(status_code=400, detail="User not found")


@router.post("/", response_model=TicketSchema, status_code=status.HTTP_201_CREATED)
async def create_category(ticket: TicketCreate, db: AsyncSession = Depends(get_db)):
    """
    Создаёт новый тикет.
    """
    # Проверка существования user
    check_user(ticket, db)
    # Создание нового тикета
    new_ticket = TicketModel(**ticket.model_dump())
    db.add(new_ticket)
    await db.commit()
    await db.refresh(new_ticket)
    return new_ticket