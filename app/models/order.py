from ..extensions import db
from enum import Enum
from datetime import datetime

class OrderStatus(str, Enum):
    PENDING = "pending"          # pendiente de pago
    PAID = "paid"                # pagada
    PREPARING = "preparing"      # preparando
    SHIPPED = "shipped"          # enviada
    CANCELLED = "cancelled"      # cancelada

class Order(db.Model):
    """Pedido/venta."""
    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.Enum(OrderStatus), default=OrderStatus.PENDING, nullable=False)
    customer_email = db.Column(db.String(150))  # simple por ahora

class OrderItem(db.Model):
    """Ítems del pedido."""
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey("order.id"), nullable=False)
    variant_id = db.Column(db.Integer, db.ForeignKey("product_variant.id"), nullable=False)
    qty = db.Column(db.Integer, nullable=False, default=1)
    unit_price = db.Column(db.Float, nullable=False, default=0.0)

    order = db.relationship("Order", backref=db.backref("items", lazy=True))
