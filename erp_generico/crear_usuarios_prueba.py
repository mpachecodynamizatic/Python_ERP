"""
Script para crear usuarios de prueba en el sistema
"""
from app import create_app, db
from app.models.usuario import Usuario

def crear_usuarios_prueba():
    """Crea varios usuarios de prueba con diferentes roles"""
    app = create_app()
    
    with app.app_context():
        print("="*60)
        print("👥 Creando usuarios de prueba...")
        print("="*60)
        print()
        
        usuarios_prueba = [
            {
                'username': 'gerente',
                'email': 'gerente@erp.com',
                'nombre': 'María',
                'apellidos': 'González López',
                'telefono': '600111222',
                'rol': 'gerente',
                'password': 'gerente123',
                'notas': 'Usuario de prueba - Gerente'
            },
            {
                'username': 'vendedor1',
                'email': 'vendedor1@erp.com',
                'nombre': 'Carlos',
                'apellidos': 'Martínez Ruiz',
                'telefono': '600222333',
                'rol': 'vendedor',
                'password': 'vendedor123',
                'notas': 'Usuario de prueba - Vendedor'
            },
            {
                'username': 'vendedor2',
                'email': 'vendedor2@erp.com',
                'nombre': 'Ana',
                'apellidos': 'Fernández Castro',
                'telefono': '600333444',
                'rol': 'vendedor',
                'password': 'vendedor123',
                'notas': 'Usuario de prueba - Vendedor'
            },
            {
                'username': 'usuario',
                'email': 'usuario@erp.com',
                'nombre': 'Pedro',
                'apellidos': 'Sánchez Pérez',
                'telefono': '600444555',
                'rol': 'usuario',
                'password': 'usuario123',
                'notas': 'Usuario de prueba - Solo lectura'
            }
        ]
        
        creados = 0
        existentes = 0
        
        for datos_usuario in usuarios_prueba:
            # Verificar si ya existe
            usuario_existente = Usuario.query.filter_by(
                username=datos_usuario['username']
            ).first()
            
            if usuario_existente:
                print(f"⚠️  Usuario '{datos_usuario['username']}' ya existe - Omitido")
                existentes += 1
                continue
            
            # Crear usuario
            usuario = Usuario(
                username=datos_usuario['username'],
                email=datos_usuario['email'],
                nombre=datos_usuario['nombre'],
                apellidos=datos_usuario['apellidos'],
                telefono=datos_usuario['telefono'],
                rol=datos_usuario['rol'],
                activo=True,
                notas=datos_usuario['notas']
            )
            usuario.set_password(datos_usuario['password'])
            
            try:
                db.session.add(usuario)
                db.session.commit()
                print(f"✅ Usuario '{datos_usuario['username']}' creado correctamente")
                creados += 1
            except Exception as e:
                db.session.rollback()
                print(f"❌ Error al crear usuario '{datos_usuario['username']}': {str(e)}")
        
        print()
        print("="*60)
        print(f"📊 Resumen:")
        print(f"   - Usuarios creados: {creados}")
        print(f"   - Usuarios existentes: {existentes}")
        print("="*60)
        print()
        
        if creados > 0:
            print("📋 Credenciales de los usuarios de prueba:")
            print("-"*60)
            for datos in usuarios_prueba:
                print(f"   Usuario: {datos['username']:15} | Contraseña: {datos['password']:12} | Rol: {datos['rol']}")
            print("-"*60)
            print()

if __name__ == '__main__':
    crear_usuarios_prueba()
