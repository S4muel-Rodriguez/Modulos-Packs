from flask_login import current_user
from flask import abort
from functools import wraps

def roles_required(*roles):
    """Permite acceso sólo si el usuario tiene alguno de los roles dados."""
    def wrapper(fn):
        @wraps(fn)
        def decorated(*args, **kwargs):
            if not current_user.is_authenticated or (current_user.role not in roles):
                return abort(403)
            return fn(*args, **kwargs)
        return decorated
    return wrapper
