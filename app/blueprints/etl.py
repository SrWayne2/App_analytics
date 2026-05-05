import os
import pandas as pd
from sqlalchemy import create_engine
from flask import Blueprint, render_template, request, current_app, flash, redirect, url_for
from werkzeug.utils import secure_filename

# Crea un Blueprint para el proceso ETL
etl_bp = Blueprint('etl', __name__)

def allowed_file(filename):
    """Verifica si la extensión del archivo está permitida."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

@etl_bp.route('/upload', methods=['GET', 'POST'])
def upload_file():
    """
    Ruta para la página de carga de archivos.
    Procesa el archivo subido, realiza el ETL básico con pandas
    y guarda los datos en SQL Server.
    """
    if request.method == 'POST':
        # Verifica si la petición tiene la parte del archivo
        if 'file' not in request.files:
            flash('No se encontró el archivo.', 'error')
            return redirect(request.url)
            
        file = request.files['file']
        
        # Si el usuario no selecciona archivo, el navegador a veces envía uno vacío
        if file.filename == '':
            flash('No se seleccionó ningún archivo.', 'error')
            return redirect(request.url)
            
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            try:
                # 1. Extracción (Extract)
                ext = filename.rsplit('.', 1)[1].lower()
                if ext == 'csv':
                    df = pd.read_csv(filepath)
                elif ext == 'xlsx':
                    df = pd.read_excel(filepath)
                elif ext == 'txt':
                    # Asumimos separador por tabulaciones o comas para txt
                    df = pd.read_csv(filepath, sep='\t')
                
                # 2. Transformación (Transform)
                # Aquí puedes añadir limpieza de datos con pandas. 
                # Por ahora, simplemente eliminaremos filas totalmente vacías
                df.dropna(how='all', inplace=True)
                
                # 3. Carga (Load) - Usando pandas.to_sql y SQLAlchemy
                engine = create_engine(current_app.config['SQLALCHEMY_DATABASE_URI'])
                
                # Usar el nombre del archivo sin extensión como nombre de la tabla
                table_name = filename.rsplit('.', 1)[0].lower()
                
                # if_exists='replace' creará o reemplazará la tabla automáticamente
                df.to_sql(table_name, engine, if_exists='replace', index=False)
                
                # Opcional: Eliminar el archivo después de procesarlo
                os.remove(filepath)
                
                flash(f'El archivo {filename} ha sido procesado e insertado en la tabla "{table_name}" exitosamente.', 'success')
                
            except Exception as e:
                flash(f'Ocurrió un error procesando el archivo: {str(e)}', 'error')
                
            return redirect(url_for('etl.upload_file'))
        else:
            flash('Tipo de archivo no permitido. Solo XLSX, TXT, y CSV.', 'error')
            return redirect(request.url)

    # Si es GET, simplemente mostramos el formulario
    return render_template('upload.html')
