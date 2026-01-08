"""
Modelos para Pedidos de Compra
"""
from app import db
from datetime import datetime


class PedidoCompra(db.Model):
    """Modelo para Pedidos de Compra"""
    __tablename__ = 'pedidos_compra'
    
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(50), unique=True, nullable=False)
    fecha = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    fecha_entrega_prevista = db.Column(db.Date)
    proveedor_id = db.Column(db.Integer, db.ForeignKey('proveedores.id'), nullable=False)
    estado = db.Column(db.String(20), default='pendiente')  # pendiente, en_preparacion, recibido, cancelado
    observaciones = db.Column(db.Text)
    
    # Campos de totales
    subtotal = db.Column(db.Numeric(10, 2), default=0)
    descuento_porcentaje = db.Column(db.Numeric(5, 2), default=0)
    descuento_importe = db.Column(db.Numeric(10, 2), default=0)
    base_imponible = db.Column(db.Numeric(10, 2), default=0)
    iva_porcentaje = db.Column(db.Numeric(5, 2), default=21)
    iva_importe = db.Column(db.Numeric(10, 2), default=0)
    total = db.Column(db.Numeric(10, 2), default=0)
    
    # Timestamps
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_modificacion = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relaciones
    proveedor = db.relationship('Proveedor', backref='pedidos_compra')
    lineas = db.relationship('PedidoCompraLinea', backref='pedido_compra', lazy='dynamic',
                            foreign_keys='PedidoCompraLinea.pedido_compra_id',
                            cascade='all, delete-orphan')
    albaranes_compra = db.relationship('AlbaranCompra', backref='pedido_compra', lazy='dynamic')
    
    def calcular_totales(self):
        """Calcular los totales del pedido"""
        self.subtotal = sum(linea.importe for linea in self.lineas)
        self.descuento_importe = self.subtotal * (self.descuento_porcentaje / 100)
        self.base_imponible = self.subtotal - self.descuento_importe
        self.iva_importe = self.base_imponible * (self.iva_porcentaje / 100)
        self.total = self.base_imponible + self.iva_importe
    
    def __repr__(self):
        return f'<PedidoCompra {self.numero}>'


class PedidoCompraLinea(db.Model):
    """Modelo para Líneas de Pedido de Compra"""
    __tablename__ = 'pedidos_compra_lineas'
    
    id = db.Column(db.Integer, primary_key=True)
    pedido_compra_id = db.Column(db.Integer, db.ForeignKey('pedidos_compra.id'), nullable=False)
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'))
    descripcion = db.Column(db.String(200), nullable=False)
    cantidad = db.Column(db.Numeric(10, 2), nullable=False)
    cantidad_recibida = db.Column(db.Numeric(10, 2), default=0)
    precio_unitario = db.Column(db.Numeric(10, 2), nullable=False)
    descuento_porcentaje = db.Column(db.Numeric(5, 2), default=0)
    importe = db.Column(db.Numeric(10, 2), nullable=False)
    
    # Relaciones
    producto = db.relationship('Producto')
    pedido = db.relationship('PedidoCompra', foreign_keys=[pedido_compra_id])
    
    @property
    def cantidad_pendiente(self):
        """Cantidad pendiente de recibir"""
        return self.cantidad - self.cantidad_recibida
    
    def calcular_importe(self):
        """Calcular el importe de la línea"""
        subtotal = self.cantidad * self.precio_unitario
        descuento = subtotal * (self.descuento_porcentaje / 100)
        self.importe = subtotal - descuento
        return self.importe
    
    def __repr__(self):
        return f'<PedidoCompraLinea {self.descripcion}>'
