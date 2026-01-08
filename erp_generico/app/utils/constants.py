"""Constantes del sistema ERP"""

# Estados de ofertas
OFERTA_BORRADOR = 'borrador'
OFERTA_ENVIADA = 'enviada'
OFERTA_ACEPTADA = 'aceptada'
OFERTA_RECHAZADA = 'rechazada'
OFERTA_CONVERTIDA = 'convertida'

ESTADOS_OFERTA = [
    (OFERTA_BORRADOR, 'Borrador'),
    (OFERTA_ENVIADA, 'Enviada'),
    (OFERTA_ACEPTADA, 'Aceptada'),
    (OFERTA_RECHAZADA, 'Rechazada'),
    (OFERTA_CONVERTIDA, 'Convertida'),
]

# Estados de pedidos
PEDIDO_PENDIENTE = 'pendiente'
PEDIDO_PARCIALMENTE_SERVIDO = 'parcialmente_servido'
PEDIDO_SERVIDO = 'servido'
PEDIDO_CANCELADO = 'cancelado'

ESTADOS_PEDIDO = [
    (PEDIDO_PENDIENTE, 'Pendiente'),
    (PEDIDO_PARCIALMENTE_SERVIDO, 'Parcialmente Servido'),
    (PEDIDO_SERVIDO, 'Servido'),
    (PEDIDO_CANCELADO, 'Cancelado'),
]

# Estados de albaranes
ALBARAN_BORRADOR = 'borrador'
ALBARAN_CONFIRMADO = 'confirmado'
ALBARAN_FACTURADO = 'facturado'

ESTADOS_ALBARAN = [
    (ALBARAN_BORRADOR, 'Borrador'),
    (ALBARAN_CONFIRMADO, 'Confirmado'),
    (ALBARAN_FACTURADO, 'Facturado'),
]

# Estados de facturas
FACTURA_BORRADOR = 'borrador'
FACTURA_EMITIDA = 'emitida'
FACTURA_COBRADA = 'cobrada'
FACTURA_ANULADA = 'anulada'

ESTADOS_FACTURA = [
    (FACTURA_BORRADOR, 'Borrador'),
    (FACTURA_EMITIDA, 'Emitida'),
    (FACTURA_COBRADA, 'Cobrada'),
    (FACTURA_ANULADA, 'Anulada'),
]

# Tipos de productos
PRODUCTO_INVENTARIABLE = 'inventariable'
PRODUCTO_SERVICIO = 'servicio'

TIPOS_PRODUCTO = [
    (PRODUCTO_INVENTARIABLE, 'Inventariable'),
    (PRODUCTO_SERVICIO, 'Servicio'),
]

# Tipos de movimientos de stock
MOVIMIENTO_ENTRADA = 'entrada'
MOVIMIENTO_SALIDA = 'salida'
MOVIMIENTO_AJUSTE = 'ajuste'

TIPOS_MOVIMIENTO = [
    (MOVIMIENTO_ENTRADA, 'Entrada'),
    (MOVIMIENTO_SALIDA, 'Salida'),
    (MOVIMIENTO_AJUSTE, 'Ajuste'),
]
