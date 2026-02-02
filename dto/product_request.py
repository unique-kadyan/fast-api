from pydantic import BaseModel, Field


class ProductRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str = Field(..., max_length=300)
    price: float = Field(..., ge=0)
    quantity: int = Field(..., ge=0)
