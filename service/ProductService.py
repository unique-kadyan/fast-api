from fastapi import Depends

from dto.product_request import ProductRequest
from model.product_model import ProductModel
from repository.product_repository import ProductRepository


class ProductService:

    def __init__(self, repo: ProductRepository = Depends()):
        self.repo = repo

    async def get_product_by_id(self, id: int):
        return await self.repo.get_by_id(id)

    async def get_all_products(self):
        return await self.repo.get_all()

    async def create_product(self, product_data: ProductRequest):
        model = ProductModel(
            name=product_data.name,
            description=product_data.description,
            price=product_data.price,
            quantity=product_data.quantity,
        )
        return await self.repo.create(model)

    async def update_product(self, id: int, product_data: ProductRequest):
        existing_product = await self.repo.get_by_id(id)
        if not existing_product:
            return None

        existing_product.name = product_data.name
        existing_product.description = product_data.description
        existing_product.price = product_data.price
        existing_product.quantity = product_data.quantity

        return await self.repo.update(existing_product)

    async def delete_product(self, id: int):
        existing_product = await self.repo.get_by_id(id)
        if not existing_product:
            return False
        await self.repo.delete(existing_product)
        return True
