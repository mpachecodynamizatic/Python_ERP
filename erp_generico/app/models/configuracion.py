"""
Modelo para Configuración del Sistema
"""
from app import db
from datetime import datetime


class Configuracion(db.Model):
    """Modelo para la configuración general del sistema"""
    __tablename__ = 'configuracion'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre_empresa = db.Column(db.String(200), nullable=False, default='ERP Genérico')
    logo_empresa = db.Column(db.String(200))  # Ruta al logo para PDFs y login
    icono_empresa = db.Column(db.String(200))  # Ruta al icono para barra de título
    fecha_actualizacion = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    @staticmethod
    def obtener_configuracion():
        """Obtener la configuración del sistema (siempre hay un único registro)"""
        config = Configuracion.query.first()
        if not config:
            # Crear configuración por defecto si no existe
            config = Configuracion(nombre_empresa='ERP Genérico')
            db.session.add(config)
            db.session.commit()
        return config
    
    def __repr__(self):
        return f'<Configuracion {self.nombre_empresa}>'
