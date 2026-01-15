from ..extensions import db

class RawMaterial(db.Model):
    """Materia prima (ej: cuero, cordones, suela)."""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    unit = db.Column(db.String(30), default="unidad")  # unidad de medida
    stock = db.Column(db.Float, default=0.0)

class BillOfMaterials(db.Model):
    """Receta: cuánto de cada materia prima requiere una variante o producto."""
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey("product.id"), nullable=False)
    raw_material_id = db.Column(db.Integer, db.ForeignKey("raw_material.id"), nullable=False)
    qty_per_unit = db.Column(db.Float, nullable=False, default=1.0)

    product = db.relationship("Product", backref=db.backref("bom_items", lazy=True))
    raw_material = db.relationship("RawMaterial")
