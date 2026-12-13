from pydantic import BaseModel


class Product(BaseModel):
    id: int
    name: str
    price_cents: int
    stock: int
