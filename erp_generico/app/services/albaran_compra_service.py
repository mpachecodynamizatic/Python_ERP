"""
Servicios para Albaranes de Compra
"""
from app import db
from app.models.albaran_compra import AlbaranCompra, AlbaranCompraLinea
from app.models.pedido_compra import PedidoCompra, PedidoCompraLinea
from app.models.producto import Producto
from datetime import datetime


class AlbaranCompraService:
    """Servicio para gestionar albaranes de compra"""
    
    @staticmethod
    def obtener_todas(page=1, per_page=25, estado=None):
        """Obtener lista paginada de albaranes de compra"""
        query = AlbaranCompra.query.order_by(AlbaranCompra.fecha.desc(), AlbaranCompra.numero.desc())
        
        if estado:
            query = query.filter_by(estado=estado)
        
        return query.paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def obtener_por_id(albaran_id):
        """Obtener un albarán de compra por ID"""
        return AlbaranCompra.query.get(albaran_id)
    
    @staticmethod
    def crear_desde_pedido(pedido_id):
        """Crear un albarán de compra desde un pedido"""
        pedido = PedidoCompra.query.get(pedido_id)
        if not pedido:
            raise ValueError("Pedido no encontrado")
        
        # Generar número
        ultimo_albaran = AlbaranCompra.query.order_by(AlbaranCompra.id.desc()).first()
        if ultimo_albaran:
            numero_actual = int(ultimo_albaran.numero.split('-')[1])
            nuevo_numero = f"AC-{numero_actual + 1:06d}"
        else:
            nuevo_numero = "AC-000001"
        
        # Crear albarán
        albaran = AlbaranCompra(
            numero=nuevo_numero,
            proveedor_id=pedido.proveedor_id,
            pedido_compra_id=pedido.id,
            fecha=datetime.utcnow().date(),
            estado='pendiente',
            observaciones=f"Generado desde pedido {pedido.numero}",
            iva_porcentaje=pedido.iva_porcentaje,
            descuento_porcentaje=pedido.descuento_porcentaje
        )
        
        db.session.add(albaran)
        db.session.flush()
        
        # Copiar líneas del pedido
        for linea_pedido in pedido.lineas:
            if linea_pedido.cantidad_pendiente > 0:
                linea = AlbaranCompraLinea(
                    albaran_compra_id=albaran.id,
                    producto_id=linea_pedido.producto_id,
                    descripcion=linea_pedido.descripcion,
                    cantidad=linea_pedido.cantidad_pendiente,
                    precio_unitario=linea_pedido.precio_unitario,
                    descuento_porcentaje=linea_pedido.descuento_porcentaje
                )
                linea.calcular_importe()
                db.session.add(linea)
                
                # Actualizar cantidad recibida en el pedido
                linea_pedido.cantidad_recibida += linea.cantidad
        
        albaran.calcular_totales()
        
        # Verificar si el pedido está completo
        pedido_completo = all(l.cantidad_pendiente == 0 for l in pedido.lineas)
        if pedido_completo:
            pedido.estado = 'recibido'
        
        db.session.commit()
        
        return albaran
    
    @staticmethod
    def cambiar_estado(albaran_id, nuevo_estado):
        """Cambiar el estado de un albarán de compra"""
        albaran = AlbaranCompra.query.get(albaran_id)
        if albaran:
            albaran.estado = nuevo_estado
            db.session.commit()
        return albaran
