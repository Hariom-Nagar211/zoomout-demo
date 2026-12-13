from fastapi import APIRouter, HTTPException

from app.products import service
from app.products.models import Product

router = APIRouter(prefix="/products", tags=["products"])


@router.get("", response_model=list[Product])
def list_products() -> list[Product]:
    return service.list_products()


@router.get("/{product_id}", response_model=Product)
def get_product(product_id: int) -> Product:
    product = service.get_product(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
