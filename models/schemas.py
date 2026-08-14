from datetime import datetime
from enum import Enum

from pydantic import BaseModel, EmailStr, Field


class PaymentStatus(str, Enum):
    PENDING = "PENDING"
    PAID = "PAID"
    FAILED = "FAILED"
    REFUNDED = "REFUNDED"
    EXPIRED = "EXPIRED"


class PaymentCreate(BaseModel):
    amount: int = Field(..., gt=0, description="Amount in cents")
    currency: str = Field(default="BRL", min_length=3, max_length=3)
    customer_email: EmailStr


class PaymentResponse(BaseModel):
    id: str
    amount: int
    currency: str
    customer_email: EmailStr
    status: PaymentStatus
    created_at: datetime
    checkout_url: str | None = None


class PaymentUpdate(BaseModel):
    status: PaymentStatus
    gateway_reference: str | None = None
