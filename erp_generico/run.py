import os
from app import create_app, db
from app.models.usuario import Usuario

# Determinar el entorno
config_name = os.getenv('FLASK_ENV', 'development')

# Crear la aplicación
app = create_app(config_name)


def inicializar_base_datos():
    """Crea las tablas y el usuario administrador si es necesario"""
    with app.app_context():
        # Crear todas las tablas
        db.create_all()
        
        # Verificar si existe al menos un usuario
        usuarios_count = Usuario.query.count()
        
        if usuarios_count == 0:
            print("\n" + "="*50)
            print("⚠️  No se encontraron usuarios en el sistema")
            print("="*50)
            print("Creando usuario administrador por defecto...")
            
            # Crear usuario administrador
            admin = Usuario(
                username='admin',
                email='admin@erp.com',
                nombre='Administrador',
                apellidos='del Sistema',
                rol='admin',
                activo=True
            )
            admin.set_password('admin123')
            
            try:
                db.session.add(admin)
                db.session.commit()
                print("✅ Usuario administrador creado exitosamente!\n")
                print("📋 Credenciales:")
                print("   Usuario: admin")
                print("   Contraseña: admin123\n")
                print("⚠️  IMPORTANTE: Cambia la contraseña después del primer inicio de sesión.")
                print("="*50 + "\n")
            except Exception as e:
                db.session.rollback()
                print(f"❌ Error al crear el usuario administrador: {str(e)}\n")


if __name__ == '__main__':
    inicializar_base_datos()
    app.run(host='0.0.0.0', port=5000, debug=True)
