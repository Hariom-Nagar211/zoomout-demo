from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.connection import init_db
from app.orders import router as orders
from app.payments import router as payments
from app.products import router as products


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(title="Corner Shop", lifespan=lifespan)
app.include_router(products.router, prefix="/api")
app.include_router(orders.router, prefix="/api")
app.include_router(payments.router, prefix="/api")
