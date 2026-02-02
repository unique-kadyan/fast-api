from sqlalchemy import Column, Integer, String, Float
from config.db_config import Base


class ProductModel(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(String(300), nullable=True)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)