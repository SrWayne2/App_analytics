import os

class Config:
    # Clave secreta para mantener las sesiones seguras
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'una-clave-secreta-muy-dificil-de-adivinar'
    
    # Configuración de base de datos Azure SQL Server
    # Puedes usar variables de entorno o cambiar los valores aquí para conectarte a tu servidor
    DB_SERVER = os.environ.get('DB_SERVER') or 'analytics-server-ronaldo-valbuena.database.windows.net'
    DB_NAME = os.environ.get('DB_NAME') or 'analyticsdb'
    DB_USER = os.environ.get('DB_USER') or 'ronaldo'
    DB_PASSWORD = os.environ.get('DB_PASSWORD') or 'NAru28072002,,'
    
    # Cadena de conexión para SQLAlchemy usando pyodbc (ODBC Driver 18 for SQL Server)
    # Incluye los parámetros necesarios para conectarse a Azure (Encrypt=yes, TrustServerCertificate=no)
    SQLALCHEMY_DATABASE_URI = f"mssql+pyodbc://{DB_USER}:{DB_PASSWORD}@{DB_SERVER}:1433/{DB_NAME}?driver=ODBC+Driver+18+for+SQL+Server&Encrypt=yes&TrustServerCertificate=no&Connection+Timeout=30"
    
    # Opcional: silenciar la advertencia de SQLAlchemy
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Carpeta donde se guardarán temporalmente los archivos subidos (XLSX, TXT, CSV)
    UPLOAD_FOLDER = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'app', 'uploads')
    
    # Archivos permitidos para subir
    ALLOWED_EXTENSIONS = {'txt', 'csv', 'xlsx'}
