from fastapi import Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..models import Product as ProductModel
from ..db_depends import get_db

async def get_existing_product(
    product_id: int,
    db: AsyncSession = Depends(get_db)
) -> ProductModel:

    stmt = select(ProductModel).where(ProductModel.id == product_id)
    result = await db.scalars(stmt)
    product = result.first()

    if product is None or not product.is_active:
        raise HTTPException(status_code=404, detail="Product not found")

    return product
