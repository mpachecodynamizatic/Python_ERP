from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from config import config

# Inicializar extensiones
db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()


def create_app(config_name='default'):
    """Factory para crear la aplicación Flask"""
    
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Inicializar extensiones con la app
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    
    # Configuración de Flask-Login
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Por favor inicia sesión para acceder a esta página.'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        from app.models.usuario import Usuario
        return Usuario.query.get(int(user_id))
    
    # Registrar blueprints
    from app.controllers import (main, clientes, proveedores, productos, ofertas, pedidos, 
                                 albaranes, facturas, pedidos_compra, albaranes_compra, 
                                 facturas_compra, auth, configuracion)
    
    app.register_blueprint(main.bp)
    app.register_blueprint(auth.auth_bp)
    app.register_blueprint(clientes.bp)
    app.register_blueprint(proveedores.bp)
    app.register_blueprint(productos.bp)
    app.register_blueprint(ofertas.ofertas_bp)
    app.register_blueprint(pedidos.pedidos_bp)
    app.register_blueprint(albaranes.albaranes_bp)
    app.register_blueprint(facturas.facturas_bp)
    app.register_blueprint(pedidos_compra.pedidos_compra_bp)
    app.register_blueprint(albaranes_compra.albaranes_compra_bp)
    app.register_blueprint(facturas_compra.facturas_compra_bp)
    app.register_blueprint(configuracion.configuracion_bp)
    
    # Context processor para hacer la configuración disponible en todos los templates
    @app.context_processor
    def inject_config():
        from app.models.configuracion import Configuracion
        config_sistema = Configuracion.obtener_configuracion()
        return dict(config_sistema=config_sistema)
    
    # Filtros personalizados para Jinja2
    from app.utils.helpers import format_currency, format_date
    app.jinja_env.filters['currency'] = format_currency
    app.jinja_env.filters['date'] = format_date
    
    return app
