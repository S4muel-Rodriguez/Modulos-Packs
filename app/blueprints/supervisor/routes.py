from flask import render_template
from flask_login import login_required
from ...utils.decorators import roles_required
from ...models import Role
from . import supervisor_bp

@supervisor_bp.get("/")
@login_required
@roles_required(Role.SUPERVISOR)
def dashboard():
    # Vistas del supervisor (monitoreo de stock, alertas…)
    return render_template("supervisor/dashboard.html")
