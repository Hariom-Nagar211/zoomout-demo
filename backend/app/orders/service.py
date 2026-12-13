from app.db.connection import connect
from app.orders.models import Order, OrderIn, OrderLine
from app.products import service as products


def create_order(order: OrderIn) -> Order:
    lines: list[OrderLine] = []
    for item in order.items:
        product = products.get_product(item.product_id)
        if product is None:
            raise ValueError(f"Unknown product {item.product_id}")
        products.take_stock(product.id, item.quantity)
        lines.append(OrderLine(product_id=product.id, quantity=item.quantity, price_cents=product.price_cents))
    total = sum(line.price_cents * line.quantity for line in lines)

    with connect() as conn:
        order_id = conn.execute("INSERT INTO orders (total_cents) VALUES (?)", (total,)).lastrowid
        conn.executemany(
            "INSERT INTO order_lines (order_id, product_id, quantity, price_cents) VALUES (?, ?, ?, ?)",
            [(order_id, line.product_id, line.quantity, line.price_cents) for line in lines],
        )
    return get_order(order_id)


def list_orders() -> list[Order]:
    with connect() as conn:
        ids = [r["id"] for r in conn.execute("SELECT id FROM orders ORDER BY id DESC")]
    return [o for o in (get_order(i) for i in ids) if o is not None]


def get_order(order_id: int) -> Order | None:
    with connect() as conn:
        row = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
        if row is None:
            return None
        lines = conn.execute("SELECT * FROM order_lines WHERE order_id = ?", (order_id,)).fetchall()
    return Order(
        id=row["id"],
        status=row["status"],
        total_cents=row["total_cents"],
        lines=[OrderLine(product_id=l["product_id"], quantity=l["quantity"], price_cents=l["price_cents"]) for l in lines],
    )


def mark_paid(order_id: int) -> None:
    with connect() as conn:
        conn.execute("UPDATE orders SET status = 'paid' WHERE id = ?", (order_id,))
