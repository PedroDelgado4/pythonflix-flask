from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from sqlalchemy import event
from sqlalchemy.engine import Engine
import sqlite3

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()  # Instancia real

def create_app(config_class=None):
    app = Flask(__name__, instance_relative_config=True)

    # Configuración
    if config_class is None:
        from .config import Config
        app.config.from_object(Config)
    else:
        app.config.from_object(config_class)

    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # Configuración de Flask-Login
    login_manager.login_view = 'auth.login'  # cambiará más adelante
    login_manager.login_message = "Debes iniciar sesión para acceder a esta página."
    login_manager.login_message_category = "warning"

    # Blueprints
    from .routes.catalog import catalog_bp
    from .routes.auth import auth_bp
    from .routes.admin import admin_bp
    app.register_blueprint(admin_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(catalog_bp)

    # Importar modelos
    from . import models

    return app


# Cargar usuario activo (necesario para Flask-Login)
from .models import User

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Activar foreign_keys para SQLite automáticamente
@event.listens_for(Engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    if isinstance(dbapi_connection, sqlite3.Connection):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON;")
        cursor.close()