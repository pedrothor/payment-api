from datetime import datetime

from sqlalchemy import Column, DateTime
from sqlalchemy import Enum as SAEnum
from sqlalchemy import Integer, String

from db import Base
from models.schemas import PaymentStatus


class Payment(Base):
    __tablename__ = "payments"

    id = Column(String, primary_key=True)
    amount = Column(Integer, nullable=False)
    currency = Column(String(3), nullable=False, default="BRL")
    customer_email = Column(String, nullable=False)
    status = Column(
        SAEnum(PaymentStatus), nullable=False, default=PaymentStatus.PENDING
    )
    gateway_reference = Column(String, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(
        DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow
    )
