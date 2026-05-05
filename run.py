from app import create_app

# Crea la aplicación Flask usando la función de fábrica (factory function)
app = create_app()

if __name__ == '__main__':
    # Ejecuta el servidor de desarrollo local de Flask
    # Activa el modo debug para que los cambios en el código recarguen el servidor automáticamente
    app.run(debug=True, host='0.0.0.0', port=5000)
