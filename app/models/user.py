from ..extensions import db, login_manager, bcrypt
from flask_login import UserMixin
from enum import Enum

class Role(str, Enum):
    OWNER = "owner"
    SUPERVISOR = "supervisor"
    STAFF = "staff"
    CUSTOMER = "customer"  # por si habilitamos cuentas de cliente

class User(db.Model, UserMixin):
    """Usuarios de la plataforma con roles (dueño, supervisor, empleado, cliente)."""
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.Enum(Role), default=Role.CUSTOMER, nullable=False)
    active = db.Column(db.Boolean, default=True)

    def set_password(self, raw_password: str):
        self.password_hash = bcrypt.generate_password_hash(raw_password).decode("utf-8")

    def check_password(self, raw_password: str) -> bool:
        return bcrypt.check_password_hash(self.password_hash, raw_password)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
