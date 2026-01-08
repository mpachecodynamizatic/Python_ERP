# Controladores (Blueprints) del ERP
from app.controllers.main import bp as main_bp
from app.controllers.clientes import bp as clientes_bp
from app.controllers.proveedores import bp as proveedores_bp
from app.controllers.productos import bp as productos_bp

__all__ = ['main_bp', 'clientes_bp', 'proveedores_bp', 'productos_bp']
