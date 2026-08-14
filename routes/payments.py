from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from db import get_db
from models import PaymentCreate, PaymentResponse, PaymentUpdate
from services import payment_service

router = APIRouter(prefix="/payments", tags=["payments"])


@router.post("", response_model=PaymentResponse, status_code=status.HTTP_201_CREATED)
def create_payment(
    data: PaymentCreate, db: Session = Depends(get_db)
) -> PaymentResponse:
    payment = payment_service.create_intent(db, data)
    return PaymentResponse(
        id=payment.id,
        amount=payment.amount,
        currency=payment.currency,
        customer_email=payment.customer_email,
        status=payment.status,
        created_at=payment.created_at,
        checkout_url=payment_service.build_checkout_url(payment),
    )


@router.get("/{payment_id}", response_model=PaymentResponse)
def get_payment(payment_id: str, db: Session = Depends(get_db)) -> PaymentResponse:
    payment = payment_service.get_by_id(db, payment_id)
    if payment is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Payment not found")
    return PaymentResponse(
        id=payment.id,
        amount=payment.amount,
        currency=payment.currency,
        customer_email=payment.customer_email,
        status=payment.status,
        created_at=payment.created_at,
    )


@router.patch("/{payment_id}/status", response_model=PaymentResponse)
def patch_payment_status(
    payment_id: str, update: PaymentUpdate, db: Session = Depends(get_db)
) -> PaymentResponse:
    payment = payment_service.update_status(db, payment_id, update)
    if payment is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Payment not found")
    return PaymentResponse(
        id=payment.id,
        amount=payment.amount,
        currency=payment.currency,
        customer_email=payment.customer_email,
        status=payment.status,
        created_at=payment.created_at,
    )
