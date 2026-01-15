from ..extensions import db
from enum import Enum
from datetime import datetime

class PaymentMethod(str, Enum):
    MANUAL = "manual"          # transferencia/efectivo confirmado por el dueño
    GATEWAY = "gateway"        # pasarela (ej: link de pago)

class PaymentStatus(str, Enum):
    INITIATED = "initiated"
    CONFIRMED = "confirmed"
    FAILED = "failed"

class Payment(db.Model):
    """Registro de pagos (stub extensible)."""
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey("order.id"), nullable=False)
    method = db.Column(db.Enum(PaymentMethod), default=PaymentMethod.MANUAL, nullable=False)
    status = db.Column(db.Enum(PaymentStatus), default=PaymentStatus.INITIATED, nullable=False)
    amount = db.Column(db.Float, nullable=False, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    order = db.relationship("Order", backref=db.backref("payments", lazy=True))
