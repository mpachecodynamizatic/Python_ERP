import os
from datetime import timedelta

class Config:
    """Configuración base de la aplicación"""
    
    # Secret key para sesiones y CSRF
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production-2026'
    
    # Base de datos SQLite
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///erp.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configuración de paginación
    ITEMS_PER_PAGE = 25
    
    # IVA por defecto (21%)
    IVA_DEFECTO = 21.0
    
    # Configuración de empresa
    EMPRESA_NOMBRE = "Mi Empresa S.L."
    EMPRESA_CIF = "B12345678"
    EMPRESA_DIRECCION = "Calle Ejemplo, 123"
    EMPRESA_CIUDAD = "Madrid"
    EMPRESA_CP = "28001"
    EMPRESA_TELEFONO = "912345678"
    EMPRESA_EMAIL = "info@miempresa.com"
    EMPRESA_WEB = "www.miempresa.com"
    
    # Configuración de documentos
    FACTURAS_SERIE_DEFECTO = "A"
    FACTURAS_VENCIMIENTO_DIAS = 30
    OFERTAS_VALIDEZ_DIAS = 15
    
    # Alertas de stock
    ALERTAS_STOCK_ACTIVAS = True


class DevelopmentConfig(Config):
    """Configuración para desarrollo"""
    DEBUG = True


class ProductionConfig(Config):
    """Configuración para producción"""
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')


# Configuración por defecto
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
