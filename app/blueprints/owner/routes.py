from flask import render_template
from flask_login import login_required
from ...utils.decorators import roles_required
from ...models import Role
from . import owner_bp

@owner_bp.get("/")
@login_required
@roles_required(Role.OWNER)
def dashboard():
    # Aquí irán KPIs reales. Por ahora, demo.
    kpis = {
        "ventas_hoy": 0,
        "stock_bajo": 0,
        "productos_activos": 0,
    }
    return render_template("owner/dashboard.html", kpis=kpis)
