"""
Modelo de Factura
"""
from datetime import datetime
from app import db


class Factura(db.Model):
    """Modelo de Factura"""
    __tablename__ = 'facturas'
    
    # Campos principales
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(50), unique=True, nullable=False, index=True)
    fecha = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    fecha_vencimiento = db.Column(db.Date)
    
    # Relación con Cliente
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    cliente = db.relationship('Cliente', backref=db.backref('facturas', lazy='dynamic'))
    
    # Relación con Pedido y Albarán origen
    pedido_id = db.Column(db.Integer, db.ForeignKey('pedidos.id'))
    pedido = db.relationship('Pedido', foreign_keys=[pedido_id], backref=db.backref('facturas', lazy='dynamic'))
    
    albaran_id = db.Column(db.Integer, db.ForeignKey('albaranes.id'))
    albaran = db.relationship('Albaran', foreign_keys=[albaran_id], backref=db.backref('facturas', lazy='dynamic'))
    
    # Estado
    estado = db.Column(db.String(20), nullable=False, default='emitida')  # emitida, pagada, vencida, anulada
    
    # Forma de pago
    forma_pago = db.Column(db.String(50))  # contado, transferencia, tarjeta, etc.
    
    # Importes
    subtotal = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    descuento_porcentaje = db.Column(db.Numeric(5, 2), default=0)
    descuento_importe = db.Column(db.Numeric(10, 2), default=0)
    base_imponible = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    iva_porcentaje = db.Column(db.Numeric(5, 2), nullable=False, default=21.0)
    iva_importe = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    total = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    
    # Pagos
    total_pagado = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    
    @property
    def pendiente_pago(self):
        """Calcula el importe pendiente de pago"""
        return self.total - self.total_pagado
    
    # Observaciones
    observaciones = db.Column(db.Text)
    
    # Auditoría
    fecha_creacion = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    fecha_modificacion = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)
    usuario_creacion = db.Column(db.String(100))
    
    def calcular_totales(self):
        """Calcula los totales de la factura"""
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
            'fecha_vencimiento': self.fecha_vencimiento.isoformat() if self.fecha_vencimiento else None,
            'cliente_id': self.cliente_id,
            'cliente_nombre': self.cliente.nombre if self.cliente else None,
            'pedido_id': self.pedido_id,
            'albaran_id': self.albaran_id,
            'estado': self.estado,
            'forma_pago': self.forma_pago,
            'subtotal': float(self.subtotal),
            'base_imponible': float(self.base_imponible),
            'iva_importe': float(self.iva_importe),
            'total': float(self.total),
            'total_pagado': float(self.total_pagado),
            'pendiente_pago': float(self.pendiente_pago),
            'observaciones': self.observaciones
        }
    
    def __repr__(self):
        return f'<Factura {self.numero}>'


class FacturaLinea(db.Model):
    """Modelo de Línea de Factura"""
    __tablename__ = 'factura_lineas'
    
    id = db.Column(db.Integer, primary_key=True)
    factura_id = db.Column(db.Integer, db.ForeignKey('facturas.id'), nullable=False)
    factura = db.relationship('Factura', backref=db.backref('lineas', lazy='dynamic', cascade='all, delete-orphan'))
    
    # Referencia al producto
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'), nullable=False)
    producto = db.relationship('Producto')
    
    # Referencia a línea de albarán (si procede)
    albaran_linea_id = db.Column(db.Integer, db.ForeignKey('albaran_lineas.id'))
    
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
        return f'<FacturaLinea {self.descripcion}>'
