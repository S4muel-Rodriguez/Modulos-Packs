from flask import render_template
from flask_login import login_required
from ...utils.decorators import roles_required
from ...models import Role
from . import staff_bp

@staff_bp.get("/")
@login_required
@roles_required(Role.STAFF)
def dashboard():
    # Vistas del empleado/encargado (picking, ventas mostrador…)
    return render_template("staff/dashboard.html")
