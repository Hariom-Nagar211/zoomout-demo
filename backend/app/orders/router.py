from fastapi import APIRouter, HTTPException

from app.orders import service
from app.orders.models import Order, OrderIn

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("", response_model=Order, status_code=201)
def create_order(order: OrderIn) -> Order:
    try:
        return service.create_order(order)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.get("", response_model=list[Order])
def list_orders() -> list[Order]:
    return service.list_orders()


@router.get("/{order_id}", response_model=Order)
def get_order(order_id: int) -> Order:
    order = service.get_order(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order
