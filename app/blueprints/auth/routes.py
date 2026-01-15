from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from . import auth_bp
from ...extensions import db
from ...models import User, Role

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    # Login ultra simple (email + password). En prod: WTForms/CSRF.
    if request.method == "POST":
        email = request.form.get("email","").strip().lower()
        password = request.form.get("password","")
        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password) and user.active:
            login_user(user)
            flash("Sesión iniciada.", "success")
            # Redirección por rol
            if user.role == Role.OWNER:
                return redirect(url_for("owner.dashboard"))
            elif user.role == Role.SUPERVISOR:
                return redirect(url_for("supervisor.dashboard"))
            elif user.role == Role.STAFF:
                return redirect(url_for("staff.dashboard"))
            else:
                return redirect(url_for("public.inicio"))
        flash("Credenciales inválidas.", "danger")
    return render_template("auth/login.html")

@auth_bp.get("/logout")
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada.", "info")
    return redirect(url_for("public.inicio"))
