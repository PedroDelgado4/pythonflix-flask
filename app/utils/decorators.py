from functools import wraps
from flask import redirect, url_for, flash
from flask_login import current_user

def admin_required(f):
    """Restringe el acceso a usuarios con rol 'admin'."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash("Debes iniciar sesión para acceder a esta página.", "warning")
            return redirect(url_for("auth.login"))
        if current_user.role != "admin":
            flash("No tienes permisos para acceder al panel de administración.", "danger")
            return redirect(url_for("catalog.get_home"))
        return f(*args, **kwargs)
    return decorated_function