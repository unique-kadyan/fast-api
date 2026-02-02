from fastapi import APIRouter, HTTPException, Depends
from typing import List

from dto.product_request import ProductRequest
from dto.product_response import ProductResponse
from service.ProductService import ProductService


router = APIRouter(prefix="/products", tags=["Products"])


@router.get("/", response_model=ProductResponse)
async def get_product_by_id(id: int, service: ProductService = Depends()):
    product = await service.get_product_by_id(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.get("/all", response_model=List[ProductResponse])
async def get_all_products(service: ProductService = Depends()):
    products = await service.get_all_products()

    if not products:
        raise HTTPException(status_code=404, detail="No products found")
    return products


@router.post("/", response_model=ProductResponse)
async def create_product(
    product_request: ProductRequest, service: ProductService = Depends()
):
    product = await service.create_product(product_request)
    return product


@router.put("/{id}", response_model=ProductResponse)
async def update_product(
    id: int, product_request: ProductRequest, service: ProductService = Depends()
):
    product = await service.update_product(id, product_request)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.delete("/{id}")
async def delete_product(id: int, service: ProductService = Depends()):
    success = await service.delete_product(id)
    if not success:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"detail": "Product deleted successfully"}
