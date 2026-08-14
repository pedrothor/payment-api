from fastapi import FastAPI

from db import Base, engine
from routes import payments_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="payment-api",
    description="Payment intent and status API. Consumed by payment-webhook-processor.",
    version="0.1.0",
)

app.include_router(payments_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
