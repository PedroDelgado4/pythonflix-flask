import os
from pathlib import Path
from dotenv import load_dotenv

# Al intentar abrir la base de datos, la ruta aquí puesta fallaba. Por ello, calculo el directorio dinámicamente para tener siempre una ruta absoluta pero funcional en cualquier PC
env_path = Path(__file__).resolve().parents[1] / '.env' / '.env'

# Cargo variables del entorno
load_dotenv(env_path)

# Clase para la configuración

class Config:
    # Clave secreta (para sesiones, etc)
    SECRET_KEY = os.getenv('SECRET_KEY', 'clave_por_defecto_insegura')

    project_root = Path(__file__).resolve().parents[1]
    db_path = project_root / 'instance' / 'database.db'
    # URL antigua de la DB
    #SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///instance/database.db')
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{db_path.as_posix()}"
    # Evita warnings de SQLAlchemy
    SQLALCHEMY_TRACK_MODIFICATIONS = False