from fastapi import Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..models import Review as ReviewMmodel
from ..db_depends import get_db


async def get_existing_review(
        review_id: int,
        db: AsyncSession = Depends(get_db)
) -> ReviewMmodel:
    stmt = select(ReviewMmodel).where(ReviewMmodel.id == review_id)
    result = await db.scalars(stmt)
    review = result.first()

    if review is None or not review.is_active:
        raise HTTPException(status_code=404, detail="Review not found")

    return review
