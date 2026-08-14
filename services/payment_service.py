import uuid

from sqlalchemy.orm import Session

from models import Payment, PaymentCreate, PaymentStatus, PaymentUpdate


def create_intent(db: Session, data: PaymentCreate) -> Payment:
    payment = Payment(
        id=str(uuid.uuid4()),
        amount=data.amount,
        currency=data.currency,
        customer_email=data.customer_email,
        status=PaymentStatus.PENDING,
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment


def get_by_id(db: Session, payment_id: str) -> Payment | None:
    return db.query(Payment).filter(Payment.id == payment_id).first()


def update_status(
    db: Session, payment_id: str, update: PaymentUpdate
) -> Payment | None:
    payment = get_by_id(db, payment_id)
    if payment is None:
        return None
    payment.status = update.status
    if update.gateway_reference:
        payment.gateway_reference = update.gateway_reference
    db.commit()
    db.refresh(payment)
    return payment


def build_checkout_url(payment: Payment) -> str:
    return f"https://checkout.example.com/pay/{payment.id}"
