from app import db
from datetime import datetime


class Proveedor(db.Model):
    """Modelo de Proveedor"""
    
    __tablename__ = 'proveedores'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(200), nullable=False)
    cif_nif = db.Column(db.String(20), nullable=False, unique=True)
    direccion = db.Column(db.String(255))
    codigo_postal = db.Column(db.String(10))
    ciudad = db.Column(db.String(100))
    pais = db.Column(db.String(100), default='España')
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(100), nullable=False)
    activo = db.Column(db.Boolean, default=True)
    fecha_alta = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_modificacion = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    notas = db.Column(db.Text)
    
    def __repr__(self):
        return f'<Proveedor {self.nombre}>'
    
    def to_dict(self):
        """Convierte el objeto a diccionario"""
        return {
            'id': self.id,
            'nombre': self.nombre,
            'cif_nif': self.cif_nif,
            'direccion': self.direccion,
            'ciudad': self.ciudad,
            'telefono': self.telefono,
            'email': self.email,
            'activo': self.activo
        }
