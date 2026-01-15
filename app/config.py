import os
from dotenv import load_dotenv

load_dotenv()  # Carga .env si existe

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "cambia_esta_clave")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///data.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
