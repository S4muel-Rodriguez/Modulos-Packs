from ..extensions import db

class Product(db.Model):
    """Producto terminado (ej: zapatilla modelo X)."""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    brand = db.Column(db.String(120))
    description = db.Column(db.Text)
    # stock_total se calcula como suma de variantes, pero dejamos un cache opcional
    stock_cached = db.Column(db.Integer, default=0)

class ProductVariant(db.Model):
    """Variantes por talla/color (ej: 43 negro)."""
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey("product.id"), nullable=False)
    size = db.Column(db.String(30))
    color = db.Column(db.String(50))
    sku = db.Column(db.String(80), unique=True)
    stock = db.Column(db.Integer, default=0)

    product = db.relationship("Product", backref=db.backref("variants", lazy=True))
