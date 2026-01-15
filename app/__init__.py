from flask import Flask
from .config import Config
from .extensions import db, login_manager, bcrypt
from .blueprints.public import public_bp
from .blueprints.auth import auth_bp
from .blueprints.owner import owner_bp
from .blueprints.supervisor import supervisor_bp
from .blueprints.staff import staff_bp

def create_app():
    """Crea y configura la aplicación Flask (App Factory)."""
    app = Flask(__name__)
    app.config.from_object(Config)

    # Inicializar extensiones (DB, login, bcrypt)
    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    # Importar modelos para crear tablas si no existen
    with app.app_context():
        from .models import user, product, raw_material, order, payment, inventory  # noqa
        db.create_all()

    # Registrar blueprints (módulos web desacoplados)
    app.register_blueprint(public_bp)
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(owner_bp, url_prefix="/owner")
    app.register_blueprint(supervisor_bp, url_prefix="/supervisor")
    app.register_blueprint(staff_bp, url_prefix="/staff")

    return app
