"""
Script para aplicar las migraciones de base de datos
"""
import os
import sys

def aplicar_migraciones():
    """Aplica las migraciones de base de datos"""
    print("="*60)
    print("🔄 Aplicando migraciones de base de datos...")
    print("="*60)
    print()
    
    # Verificar que estamos en el directorio correcto
    if not os.path.exists('app'):
        print("❌ Error: Este script debe ejecutarse desde el directorio erp_generico")
        sys.exit(1)
    
    # Paso 1: Crear migración
    print("📝 Paso 1: Creando migración para usuarios...")
    ret = os.system('flask db migrate -m "Agregar tabla de usuarios y sistema de autenticacion"')
    
    if ret != 0:
        print("\n⚠️  Si ya existe la migración, continuamos...")
    else:
        print("✅ Migración creada\n")
    
    # Paso 2: Aplicar migración
    print("📝 Paso 2: Aplicando migraciones...")
    ret = os.system('flask db upgrade')
    
    if ret == 0:
        print("✅ Migraciones aplicadas correctamente\n")
    else:
        print("❌ Error al aplicar migraciones\n")
        sys.exit(1)
    
    # Paso 3: Verificar/Crear usuario admin
    print("📝 Paso 3: Verificando usuario administrador...")
    ret = os.system('python crear_admin.py')
    
    print()
    print("="*60)
    print("✅ ¡Proceso completado!")
    print("="*60)
    print()
    print("🚀 Puedes iniciar la aplicación con: python run.py")
    print()

if __name__ == '__main__':
    aplicar_migraciones()
