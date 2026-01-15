# Punto de entrada para ejecutar la app (flask run o gunicorn en producción)
from app import create_app

app = create_app()

if __name__ == "__main__":
    # debug=True solo en desarrollo
    app.run(debug=True)
