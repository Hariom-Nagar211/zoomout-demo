from app.db.connection import connect
from app.products.models import Product


def list_products() -> list[Product]:
    with connect() as conn:
        rows = conn.execute("SELECT * FROM products ORDER BY name").fetchall()
    return [Product(**dict(r)) for r in rows]


def get_product(product_id: int) -> Product | None:
    with connect() as conn:
        row = conn.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    return Product(**dict(row)) if row else None


def take_stock(product_id: int, quantity: int) -> None:
    with connect() as conn:
        updated = conn.execute(
            "UPDATE products SET stock = stock - ? WHERE id = ? AND stock >= ?",
            (quantity, product_id, quantity),
        ).rowcount
    if updated == 0:
        raise ValueError(f"Not enough stock for product {product_id}")
