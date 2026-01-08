"""
Modelos para Albaranes de Compra
"""
from app import db
from datetime import datetime


class AlbaranCompra(db.Model):
    """Modelo para Albaranes de Compra"""
    __tablename__ = 'albaranes_compra'
    
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(50), unique=True, nullable=False)
    fecha = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    proveedor_id = db.Column(db.Integer, db.ForeignKey('proveedores.id'), nullable=False)
    pedido_compra_id = db.Column(db.Integer, db.ForeignKey('pedidos_compra.id'))
    estado = db.Column(db.String(20), default='pendiente')  # pendiente, recibido, verificado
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
    proveedor = db.relationship('Proveedor', backref='albaranes_compra')
    pedido = db.relationship('PedidoCompra', foreign_keys=[pedido_compra_id])
    lineas = db.relationship('AlbaranCompraLinea', backref='albaran_compra', lazy='dynamic',
                            foreign_keys='AlbaranCompraLinea.albaran_compra_id',
                            cascade='all, delete-orphan')
    facturas_compra = db.relationship('FacturaCompra', backref='albaran_compra', lazy='dynamic')
    
    def calcular_totales(self):
        """Calcular los totales del albarán"""
        self.subtotal = sum(linea.importe for linea in self.lineas)
        self.descuento_importe = self.subtotal * (self.descuento_porcentaje / 100)
        self.base_imponible = self.subtotal - self.descuento_importe
        self.iva_importe = self.base_imponible * (self.iva_porcentaje / 100)
        self.total = self.base_imponible + self.iva_importe
    
    def __repr__(self):
        return f'<AlbaranCompra {self.numero}>'


class AlbaranCompraLinea(db.Model):
    """Modelo para Líneas de Albarán de Compra"""
    __tablename__ = 'albaranes_compra_lineas'
    
    id = db.Column(db.Integer, primary_key=True)
    albaran_compra_id = db.Column(db.Integer, db.ForeignKey('albaranes_compra.id'), nullable=False)
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'))
    descripcion = db.Column(db.String(200), nullable=False)
    cantidad = db.Column(db.Numeric(10, 2), nullable=False)
    precio_unitario = db.Column(db.Numeric(10, 2), nullable=False)
    descuento_porcentaje = db.Column(db.Numeric(5, 2), default=0)
    importe = db.Column(db.Numeric(10, 2), nullable=False)
    
    # Relaciones
    producto = db.relationship('Producto')
    albaran = db.relationship('AlbaranCompra', foreign_keys=[albaran_compra_id])
    
    def calcular_importe(self):
        """Calcular el importe de la línea"""
        subtotal = self.cantidad * self.precio_unitario
        descuento = subtotal * (self.descuento_porcentaje / 100)
        self.importe = subtotal - descuento
        return self.importe
    
    def __repr__(self):
        return f'<AlbaranCompraLinea {self.descripcion}>'
