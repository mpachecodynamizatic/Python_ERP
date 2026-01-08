"""
Servicios para Pedidos de Compra
"""
from app import db
from app.models.pedido_compra import PedidoCompra, PedidoCompraLinea
from app.models.producto import Producto
from datetime import datetime


class PedidoCompraService:
    """Servicio para gestionar pedidos de compra"""
    
    @staticmethod
    def obtener_todas(page=1, per_page=25, estado=None):
        """Obtener lista paginada de pedidos de compra"""
        query = PedidoCompra.query.order_by(PedidoCompra.fecha.desc(), PedidoCompra.numero.desc())
        
        if estado:
            query = query.filter_by(estado=estado)
        
        return query.paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def obtener_por_id(pedido_id):
        """Obtener un pedido de compra por ID"""
        return PedidoCompra.query.get(pedido_id)
    
    @staticmethod
    def crear(datos_pedido, lineas_datos):
        """Crear un nuevo pedido de compra"""
        # Generar número
        ultimo_pedido = PedidoCompra.query.order_by(PedidoCompra.id.desc()).first()
        if ultimo_pedido:
            numero_actual = int(ultimo_pedido.numero.split('-')[1])
            nuevo_numero = f"PC-{numero_actual + 1:06d}"
        else:
            nuevo_numero = "PC-000001"
        
        # Crear pedido
        pedido = PedidoCompra(
            numero=nuevo_numero,
            proveedor_id=datos_pedido['proveedor_id'],
            fecha=datos_pedido['fecha'],
            fecha_entrega_prevista=datos_pedido.get('fecha_entrega_prevista'),
            estado='pendiente',
            observaciones=datos_pedido.get('observaciones'),
            iva_porcentaje=datos_pedido.get('iva_porcentaje', 21),
            descuento_porcentaje=datos_pedido.get('descuento_porcentaje', 0)
        )
        
        db.session.add(pedido)
        db.session.flush()
        
        # Crear líneas
        for linea_data in lineas_datos:
            producto = Producto.query.get(linea_data['producto_id'])
            linea = PedidoCompraLinea(
                pedido_compra_id=pedido.id,
                producto_id=producto.id,
                descripcion=f"{producto.codigo} - {producto.nombre}",
                cantidad=linea_data['cantidad'],
                precio_unitario=linea_data['precio_unitario'],
                descuento_porcentaje=linea_data.get('descuento', 0)
            )
            linea.calcular_importe()
            db.session.add(linea)
        
        pedido.calcular_totales()
        db.session.commit()
        
        return pedido
    
    @staticmethod
    def cambiar_estado(pedido_id, nuevo_estado):
        """Cambiar el estado de un pedido de compra"""
        pedido = PedidoCompra.query.get(pedido_id)
        if pedido:
            pedido.estado = nuevo_estado
            db.session.commit()
        return pedido
