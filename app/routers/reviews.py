from fastapi import Request
from app.dependencies.products import get_existing_product
from app.dependencies.reviews import get_existing_review
from app.dependencies.users import get_current_buyer
from app.models.users import User as UserModel
from app.auth import get_current_seller, get_current_user

from fastapi import APIRouter, Depends, HTTPException
from typing import List

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
# from sqlalchemy.orm import Session
from starlette import status

from app.models import Review as ReviewModel, Product as ProductModel
from app.schemas import ReviewCreate, ReviewUpdate, ReviewOut

from app.db_depends import get_db
from app.service import update_product_rating
from app.validators import validate_user_as_author_or_admin

# Создаём маршрутизатор для обзоров
router = APIRouter(
    # prefix="/reviews",
    tags=["reviews"],
)


@router.get("/reviews/", response_model=List[ReviewOut])
async def get_all_reviews(request: Request, db: AsyncSession = Depends(get_db)):
    """
    Отдаёт список всех обзоров
    """
    stmt = select(ReviewModel).where(ReviewModel.is_active == True)
    prods_selected = await db.scalars(stmt)
    return prods_selected.all()


@router.get("/products/{product_id}/reviews/", response_model=List[ReviewOut])
async def get_product_review(
        product: ProductModel = Depends(get_existing_product),
        # db: AsyncSession = Depends(get_db)
):
    print(product.name)
    return product.reviews


@router.post("/reviews/", response_model=ReviewOut)
async def create_review(review: ReviewCreate,
                        db: AsyncSession = Depends(get_db),
                        user: UserModel = Depends(get_current_buyer),
                        product: ProductModel = Depends(get_existing_product)):
    """
    Создаёт новый отзыв, привязанный к текущему покупателю (только для 'buyer').
    """

    db_review = ReviewModel(**review.model_dump())
    db.add(db_review)
    update_product_rating(db = db,
                        product_id=review.product_id)
    await db.commit()
    await db.refresh(db_review)
    return db_review


@router.delete("/reviews/{review_id}", status_code=status.HTTP_202_ACCEPTED)
async def delete_review(
        review: ReviewModel = Depends(get_existing_review),
        user: UserModel = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    # Проверка прав: автор или админ
    validate_user_as_author_or_admin(data=review,
                                     user=user)

    # Логическое удаление
    review.is_active = False
    await db.commit()

    return {"message": "Review deleted"}
