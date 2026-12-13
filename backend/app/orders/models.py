from pydantic import BaseModel, Field


class OrderItemIn(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


class OrderIn(BaseModel):
    items: list[OrderItemIn] = Field(min_length=1)


class OrderLine(BaseModel):
    product_id: int
    quantity: int
    price_cents: int


class Order(BaseModel):
    id: int
    status: str
    total_cents: int
    lines: list[OrderLine]
