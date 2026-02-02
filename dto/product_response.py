from pydantic import BaseModel

class ProductResponse(BaseModel):
    id: int
    name: str
    price: int
    description: str
    model_config = {"from_attributes": True}
