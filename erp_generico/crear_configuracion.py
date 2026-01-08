"""
Script para crear la tabla de configuración
"""
from app import create_app, db
from app.models.configuracion import Configuracion

app = create_app()

with app.app_context():
    # Crear la tabla de configuración
    db.create_all()
    
    # Crear configuración por defecto si no existe
    config = Configuracion.query.first()
    if not config:
        config = Configuracion(nombre_empresa='ERP Genérico')
        db.session.add(config)
        db.session.commit()
        print("✓ Configuración inicial creada")
    else:
        print("✓ La configuración ya existe")
    
    print("✓ Tabla de configuración lista")
