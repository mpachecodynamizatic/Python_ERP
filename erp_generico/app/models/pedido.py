"""
Modelo de Pedido
"""
from datetime import datetime
from app import db


class Pedido(db.Model):
    """Modelo de Pedido de Venta"""
    __tablename__ = 'pedidos'
    
    # Campos principales
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(50), unique=True, nullable=False, index=True)
    fecha = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    fecha_entrega_prevista = db.Column(db.Date)
    
    # Relación con Cliente
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    cliente = db.relationship('Cliente', backref=db.backref('pedidos', lazy='dynamic'))
    
    # Relación con Oferta origen
    oferta_id = db.Column(db.Integer, db.ForeignKey('ofertas.id'))
    oferta = db.relationship('Oferta', foreign_keys=[oferta_id], backref=db.backref('pedidos', lazy='dynamic'))
    
    # Estado
    estado = db.Column(db.String(20), nullable=False, default='pendiente')  # pendiente, en_preparacion, enviado, entregado, cancelado
    
    # Importes
    subtotal = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    descuento_porcentaje = db.Column(db.Numeric(5, 2), default=0)
    descuento_importe = db.Column(db.Numeric(10, 2), default=0)
    base_imponible = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    iva_porcentaje = db.Column(db.Numeric(5, 2), nullable=False, default=21.0)
    iva_importe = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    total = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    
    # Dirección de entrega (puede ser diferente a la del cliente)
    direccion_entrega = db.Column(db.String(255))
    codigo_postal_entrega = db.Column(db.String(10))
    ciudad_entrega = db.Column(db.String(100))
    
    # Observaciones
    observaciones = db.Column(db.Text)
    
    # Auditoría
    fecha_creacion = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    fecha_modificacion = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)
    usuario_creacion = db.Column(db.String(100))
    
    def calcular_totales(self):
        """Calcula los totales del pedido"""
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
            'fecha_entrega_prevista': self.fecha_entrega_prevista.isoformat() if self.fecha_entrega_prevista else None,
            'cliente_id': self.cliente_id,
            'cliente_nombre': self.cliente.nombre if self.cliente else None,
            'oferta_id': self.oferta_id,
            'estado': self.estado,
            'subtotal': float(self.subtotal),
            'base_imponible': float(self.base_imponible),
            'iva_importe': float(self.iva_importe),
            'total': float(self.total),
            'observaciones': self.observaciones
        }
    
    def __repr__(self):
        return f'<Pedido {self.numero}>'


class PedidoLinea(db.Model):
    """Modelo de Línea de Pedido"""
    __tablename__ = 'pedido_lineas'
    
    id = db.Column(db.Integer, primary_key=True)
    pedido_id = db.Column(db.Integer, db.ForeignKey('pedidos.id'), nullable=False)
    pedido = db.relationship('Pedido', backref=db.backref('lineas', lazy='dynamic', cascade='all, delete-orphan'))
    
    # Referencia al producto
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'), nullable=False)
    producto = db.relationship('Producto')
    
    # Datos de la línea
    orden = db.Column(db.Integer, nullable=False, default=0)
    descripcion = db.Column(db.String(500), nullable=False)
    cantidad = db.Column(db.Numeric(10, 2), nullable=False, default=1)
    cantidad_servida = db.Column(db.Numeric(10, 2), nullable=False, default=0)  # Cantidad ya entregada
    precio_unitario = db.Column(db.Numeric(10, 2), nullable=False)
    descuento_porcentaje = db.Column(db.Numeric(5, 2), default=0)
    descuento_importe = db.Column(db.Numeric(10, 2), default=0)
    importe = db.Column(db.Numeric(10, 2), nullable=False)
    
    @property
    def cantidad_pendiente(self):
        """Calcula la cantidad pendiente de servir"""
        return self.cantidad - self.cantidad_servida
    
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
            'cantidad_servida': float(self.cantidad_servida),
            'cantidad_pendiente': float(self.cantidad_pendiente),
            'precio_unitario': float(self.precio_unitario),
            'descuento_porcentaje': float(self.descuento_porcentaje),
            'importe': float(self.importe)
        }
    
    def __repr__(self):
        return f'<PedidoLinea {self.descripcion}>'
