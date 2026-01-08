"""
Modelos para Facturas de Compra
"""
from app import db
from datetime import datetime, timedelta


class FacturaCompra(db.Model):
    """Modelo para Facturas de Compra"""
    __tablename__ = 'facturas_compra'
    
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(50), unique=True, nullable=False)
    numero_proveedor = db.Column(db.String(50))  # Número de factura del proveedor
    fecha = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    fecha_vencimiento = db.Column(db.Date)
    proveedor_id = db.Column(db.Integer, db.ForeignKey('proveedores.id'), nullable=False)
    albaran_compra_id = db.Column(db.Integer, db.ForeignKey('albaranes_compra.id'))
    estado = db.Column(db.String(20), default='pendiente')  # pendiente, contabilizada, pagada, vencida
    observaciones = db.Column(db.Text)
    
    # Campos de totales
    subtotal = db.Column(db.Numeric(10, 2), default=0)
    descuento_porcentaje = db.Column(db.Numeric(5, 2), default=0)
    descuento_importe = db.Column(db.Numeric(10, 2), default=0)
    base_imponible = db.Column(db.Numeric(10, 2), default=0)
    iva_porcentaje = db.Column(db.Numeric(5, 2), default=21)
    iva_importe = db.Column(db.Numeric(10, 2), default=0)
    total = db.Column(db.Numeric(10, 2), default=0)
    total_pagado = db.Column(db.Numeric(10, 2), default=0)
    
    # Timestamps
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_modificacion = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relaciones
    proveedor = db.relationship('Proveedor', backref='facturas_compra')
    albaran = db.relationship('AlbaranCompra', foreign_keys=[albaran_compra_id])
    lineas = db.relationship('FacturaCompraLinea', backref='factura_compra', lazy='dynamic',
                            foreign_keys='FacturaCompraLinea.factura_compra_id',
                            cascade='all, delete-orphan')
    
    @property
    def pendiente_pago(self):
        """Calcular el importe pendiente de pago"""
        return self.total - self.total_pagado
    
    def calcular_totales(self):
        """Calcular los totales de la factura"""
        self.subtotal = sum(linea.importe for linea in self.lineas)
        self.descuento_importe = self.subtotal * (self.descuento_porcentaje / 100)
        self.base_imponible = self.subtotal - self.descuento_importe
        self.iva_importe = self.base_imponible * (self.iva_porcentaje / 100)
        self.total = self.base_imponible + self.iva_importe
    
    def __repr__(self):
        return f'<FacturaCompra {self.numero}>'


class FacturaCompraLinea(db.Model):
    """Modelo para Líneas de Factura de Compra"""
    __tablename__ = 'facturas_compra_lineas'
    
    id = db.Column(db.Integer, primary_key=True)
    factura_compra_id = db.Column(db.Integer, db.ForeignKey('facturas_compra.id'), nullable=False)
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'))
    descripcion = db.Column(db.String(200), nullable=False)
    cantidad = db.Column(db.Numeric(10, 2), nullable=False)
    precio_unitario = db.Column(db.Numeric(10, 2), nullable=False)
    descuento_porcentaje = db.Column(db.Numeric(5, 2), default=0)
    importe = db.Column(db.Numeric(10, 2), nullable=False)
    
    # Relaciones
    producto = db.relationship('Producto')
    factura = db.relationship('FacturaCompra', foreign_keys=[factura_compra_id])
    
    def calcular_importe(self):
        """Calcular el importe de la línea"""
        subtotal = self.cantidad * self.precio_unitario
        descuento = subtotal * (self.descuento_porcentaje / 100)
        self.importe = subtotal - descuento
        return self.importe
    
    def __repr__(self):
        return f'<FacturaCompraLinea {self.descripcion}>'
