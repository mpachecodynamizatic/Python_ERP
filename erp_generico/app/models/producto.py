from app import db
from datetime import datetime


class Producto(db.Model):
    """Modelo de Producto"""
    
    __tablename__ = 'productos'
    
    TIPO_INVENTARIABLE = 'inventariable'
    TIPO_SERVICIO = 'servicio'
    
    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(50), nullable=False, unique=True)
    nombre = db.Column(db.String(200), nullable=False)
    descripcion = db.Column(db.Text)
    tipo = db.Column(db.String(20), nullable=False, default=TIPO_INVENTARIABLE)
    precio = db.Column(db.Numeric(10, 2), nullable=False)
    stock_actual = db.Column(db.Integer, default=0)
    stock_minimo = db.Column(db.Integer, default=0)
    activo = db.Column(db.Boolean, default=True)
    fecha_alta = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_modificacion = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Producto {self.codigo} - {self.nombre}>'
    
    @property
    def es_inventariable(self):
        return self.tipo == self.TIPO_INVENTARIABLE
    
    @property
    def es_servicio(self):
        return self.tipo == self.TIPO_SERVICIO
    
    @property
    def stock_bajo_minimo(self):
        """Retorna True si el stock está por debajo del mínimo"""
        if self.es_inventariable:
            return self.stock_actual < self.stock_minimo
        return False
    
    def to_dict(self):
        return {
            'id': self.id,
            'codigo': self.codigo,
            'nombre': self.nombre,
            'tipo': self.tipo,
            'precio': float(self.precio),
            'stock_actual': self.stock_actual,
            'stock_minimo': self.stock_minimo,
            'stock_bajo_minimo': self.stock_bajo_minimo
        }
