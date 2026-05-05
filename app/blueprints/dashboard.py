from flask import Blueprint, render_template

# Crea un Blueprint para el dashboard. 
# Esto nos permite organizar las rutas relacionadas al inicio.
dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def index():
    """
    Ruta principal (homepage).
    Renderiza la plantilla dashboard.html donde estará incrustado Power BI.
    """
    return render_template('dashboard.html')
