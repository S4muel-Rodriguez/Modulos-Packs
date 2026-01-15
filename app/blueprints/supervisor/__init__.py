from flask import Blueprint
supervisor_bp = Blueprint("supervisor", __name__, template_folder="../../templates")
from . import routes  # noqa
