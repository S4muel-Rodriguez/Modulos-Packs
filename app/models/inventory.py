from ..extensions import db
from enum import Enum
from datetime import datetime

class MovementType(str, Enum):
    IN = "in"     # ingreso (compra, producción)
    OUT = "out"   # egreso (venta, merma)

class InventoryMovement(db.Model):
    """Kardex simple para auditar movimientos de stock de variantes y/o materia prima."""
    id = db.Column(db.Integer, primary_key=True)
    when = db.Column(db.DateTime, default=datetime.utcnow)
    ref = db.Column(db.String(120))  # referencia (ej: order#123, ajuste, etc.)
    movement = db.Column(db.Enum(MovementType), nullable=False)
    variant_id = db.Column(db.Integer)       # opcional: stock de producto
    raw_material_id = db.Column(db.Integer)  # opcional: stock de materia prima
    qty = db.Column(db.Float, nullable=False, default=0.0)
