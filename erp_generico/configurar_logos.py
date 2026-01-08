"""
Script para configurar los logos de la empresa desde archivos existentes
"""
import os
import sys
import shutil

# Añadir el directorio padre al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Deshabilitar el modo debug
os.environ['FLASK_ENV'] = 'production'
os.environ['FLASK_DEBUG'] = '0'

from app import create_app, db
from app.models.configuracion import Configuracion

def configurar_logos():
    """Configura los logos desde los archivos en la raíz del proyecto"""
    app = create_app()
    app.config['DEBUG'] = False
    
    with app.app_context():
        # Obtener configuración
        config = Configuracion.obtener_configuracion()
        
        # Rutas de origen
        ruta_raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        logo_origen = os.path.join(ruta_raiz, 'LogoEmpresa.png')
        icono_origen = os.path.join(ruta_raiz, 'IconoEmpresa.png')
        
        # Crear directorio destino si no existe
        destino_dir = os.path.join('app', 'static', 'img', 'empresa')
        os.makedirs(destino_dir, exist_ok=True)
        
        # Copiar y configurar logo
        if os.path.exists(logo_origen):
            logo_destino = os.path.join(destino_dir, 'LogoEmpresa.png')
            shutil.copy2(logo_origen, logo_destino)
            config.logo_empresa = 'img/empresa/LogoEmpresa.png'
            print(f"✓ Logo copiado: {logo_destino}")
        else:
            print(f"✗ No se encontró: {logo_origen}")
        
        # Copiar y configurar icono
        if os.path.exists(icono_origen):
            icono_destino = os.path.join(destino_dir, 'IconoEmpresa.png')
            shutil.copy2(icono_origen, icono_destino)
            config.icono_empresa = 'img/empresa/IconoEmpresa.png'
            print(f"✓ Icono copiado: {icono_destino}")
        else:
            print(f"✗ No se encontró: {icono_origen}")
        
        # Guardar cambios
        db.session.commit()
        print("\n✓ Configuración actualizada correctamente")
        print(f"  - Logo: {config.logo_empresa}")
        print(f"  - Icono: {config.icono_empresa}")

if __name__ == '__main__':
    configurar_logos()
