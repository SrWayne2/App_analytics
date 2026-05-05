from flask import Flask
from config import Config
import os

def create_app(config_class=Config):
    # Inicializa la aplicación Flask
    app = Flask(__name__)
    
    # Carga la configuración desde config.py
    app.config.from_object(config_class)

    # Crea la carpeta de subidas si no existe
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])

    # Registra los "blueprints" (módulos) de la aplicación
    from app.blueprints.dashboard import dashboard_bp
    from app.blueprints.etl import etl_bp

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(etl_bp)

    return app
