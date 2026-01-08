"""
Script para crear el primer usuario administrador del sistema
"""
from app import create_app, db
from app.models.usuario import Usuario

def crear_admin():
    """Crea el usuario administrador por defecto"""
    app = create_app()
    
    with app.app_context():
        # Verificar si ya existe un usuario admin
        admin = Usuario.query.filter_by(username='admin').first()
        
        if admin:
            print("⚠️  Ya existe un usuario 'admin' en el sistema.")
            respuesta = input("¿Deseas restablecer su contraseña? (s/n): ")
            if respuesta.lower() == 's':
                admin.set_password('admin123')
                db.session.commit()
                print("✅ Contraseña del usuario 'admin' restablecida a 'admin123'")
            else:
                print("❌ Operación cancelada.")
            return
        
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
            print("✅ Usuario administrador creado exitosamente!")
            print("\n📋 Credenciales:")
            print("   Usuario: admin")
            print("   Contraseña: admin123")
            print("\n⚠️  IMPORTANTE: Cambia la contraseña después del primer inicio de sesión.")
        except Exception as e:
            db.session.rollback()
            print(f"❌ Error al crear el usuario administrador: {str(e)}")

if __name__ == '__main__':
    crear_admin()
