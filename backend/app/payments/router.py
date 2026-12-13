from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.payments import service

router = APIRouter(prefix="/payments", tags=["payments"])


class PaymentIn(BaseModel):
    order_id: int
    card_token: str


class Payment(BaseModel):
    order_id: int
    charge_id: str
    amount_cents: int


@router.post("", response_model=Payment, status_code=201)
def pay(payment: PaymentIn) -> Payment:
    try:
        return Payment(**service.pay_order(payment.order_id, payment.card_token))
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))
