from flask import render_template, Blueprint
from . import public_bp

@public_bp.get("/")
def inicio():
    return render_template("public/inicio.html")

@public_bp.get("/acerca")
def acerca():
    return render_template("public/acerca.html")

@public_bp.get("/contacto")
def contacto():
    return render_template("public/contacto.html")
