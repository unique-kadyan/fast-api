from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_config import init_db
from model.product_model import ProductModel

class ProductRepository:
    def __init__(self, db: AsyncSession = Depends(init_db)):
        self.db = db


    async def get_by_id(self, id: int):
        result = await self.db.execute(select(ProductModel).filter(ProductModel.id == id))
        return result.scalars().first()

    async def get_all(self):
        result = await self.db.execute(select(ProductModel))
        return result.scalars().all()

    async def create(self, product: ProductModel):
        self.db.add(product)
        await self.db.commit()
        await self.db.refresh(product)
        return product

    async def update(self, product: ProductModel):
        await self.db.merge(product)
        await self.db.commit()
        await self.db.refresh(product)
        return product

    async def delete(self, product: ProductModel):
        await self.db.delete(product)
        await self.db.commit()
