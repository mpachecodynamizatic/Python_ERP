"""
Modelo de Oferta
"""
from datetime import datetime
from app import db


class Oferta(db.Model):
    """Modelo de Oferta (presupuesto)"""
    __tablename__ = 'ofertas'
    
    # Campos principales
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(50), unique=True, nullable=False, index=True)
    fecha = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    fecha_validez = db.Column(db.Date)
    
    # Relación con Cliente
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    cliente = db.relationship('Cliente', backref=db.backref('ofertas', lazy='dynamic'))
    
    # Estado
    estado = db.Column(db.String(20), nullable=False, default='borrador')  # borrador, enviada, aceptada, rechazada, caducada
    
    # Importes
    subtotal = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    descuento_porcentaje = db.Column(db.Numeric(5, 2), default=0)
    descuento_importe = db.Column(db.Numeric(10, 2), default=0)
    base_imponible = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    iva_porcentaje = db.Column(db.Numeric(5, 2), nullable=False, default=21.0)
    iva_importe = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    total = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    
    # Observaciones
    observaciones = db.Column(db.Text)
    
    # Auditoría
    fecha_creacion = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    fecha_modificacion = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)
    usuario_creacion = db.Column(db.String(100))
    
    # Relación con Pedido (conversión)
    pedido_id = db.Column(db.Integer, db.ForeignKey('pedidos.id'))
    
    def calcular_totales(self):
        """Calcula los totales de la oferta"""
        self.subtotal = sum(linea.importe for linea in self.lineas)
        self.descuento_importe = self.subtotal * (self.descuento_porcentaje / 100)
        self.base_imponible = self.subtotal - self.descuento_importe
        self.iva_importe = self.base_imponible * (self.iva_porcentaje / 100)
        self.total = self.base_imponible + self.iva_importe
    
    def to_dict(self):
        """Convierte el objeto a diccionario"""
        return {
            'id': self.id,
            'numero': self.numero,
            'fecha': self.fecha.isoformat() if self.fecha else None,
            'fecha_validez': self.fecha_validez.isoformat() if self.fecha_validez else None,
            'cliente_id': self.cliente_id,
            'cliente_nombre': self.cliente.nombre if self.cliente else None,
            'estado': self.estado,
            'subtotal': float(self.subtotal),
            'base_imponible': float(self.base_imponible),
            'iva_importe': float(self.iva_importe),
            'total': float(self.total),
            'observaciones': self.observaciones
        }
    
    def __repr__(self):
        return f'<Oferta {self.numero}>'


class OfertaLinea(db.Model):
    """Modelo de Línea de Oferta"""
    __tablename__ = 'oferta_lineas'
    
    id = db.Column(db.Integer, primary_key=True)
    oferta_id = db.Column(db.Integer, db.ForeignKey('ofertas.id'), nullable=False)
    oferta = db.relationship('Oferta', backref=db.backref('lineas', lazy='dynamic', cascade='all, delete-orphan'))
    
    # Referencia al producto
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'), nullable=False)
    producto = db.relationship('Producto')
    
    # Datos de la línea
    orden = db.Column(db.Integer, nullable=False, default=0)
    descripcion = db.Column(db.String(500), nullable=False)
    cantidad = db.Column(db.Numeric(10, 2), nullable=False, default=1)
    precio_unitario = db.Column(db.Numeric(10, 2), nullable=False)
    descuento_porcentaje = db.Column(db.Numeric(5, 2), default=0)
    descuento_importe = db.Column(db.Numeric(10, 2), default=0)
    importe = db.Column(db.Numeric(10, 2), nullable=False)
    
    def calcular_importe(self):
        """Calcula el importe de la línea"""
        self.descuento_importe = (self.cantidad * self.precio_unitario) * (self.descuento_porcentaje / 100)
        self.importe = (self.cantidad * self.precio_unitario) - self.descuento_importe
    
    def to_dict(self):
        """Convierte el objeto a diccionario"""
        return {
            'id': self.id,
            'producto_id': self.producto_id,
            'descripcion': self.descripcion,
            'cantidad': float(self.cantidad),
            'precio_unitario': float(self.precio_unitario),
            'descuento_porcentaje': float(self.descuento_porcentaje),
            'importe': float(self.importe)
        }
    
    def __repr__(self):
        return f'<OfertaLinea {self.descripcion}>'
