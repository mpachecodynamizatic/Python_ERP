"""
Servicios para Facturas de Compra
"""
from app import db
from app.models.factura_compra import FacturaCompra, FacturaCompraLinea
from app.models.albaran_compra import AlbaranCompra
from datetime import datetime, timedelta


class FacturaCompraService:
    """Servicio para gestionar facturas de compra"""
    
    @staticmethod
    def obtener_todas(page=1, per_page=25, estado=None):
        """Obtener lista paginada de facturas de compra"""
        query = FacturaCompra.query.order_by(FacturaCompra.fecha.desc(), FacturaCompra.numero.desc())
        
        if estado:
            query = query.filter_by(estado=estado)
        
        return query.paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def obtener_por_id(factura_id):
        """Obtener una factura de compra por ID"""
        return FacturaCompra.query.get(factura_id)
    
    @staticmethod
    def crear_desde_albaran(albaran_id):
        """Crear una factura de compra desde un albarán"""
        albaran = AlbaranCompra.query.get(albaran_id)
        if not albaran:
            raise ValueError("Albarán no encontrado")
        
        # Generar número
        ultimo_factura = FacturaCompra.query.order_by(FacturaCompra.id.desc()).first()
        if ultimo_factura:
            numero_actual = int(ultimo_factura.numero.split('-')[1])
            nuevo_numero = f"FC-{numero_actual + 1:06d}"
        else:
            nuevo_numero = "FC-000001"
        
        # Crear factura
        fecha = datetime.utcnow().date()
        factura = FacturaCompra(
            numero=nuevo_numero,
            proveedor_id=albaran.proveedor_id,
            albaran_compra_id=albaran.id,
            fecha=fecha,
            fecha_vencimiento=fecha + timedelta(days=30),  # 30 días por defecto
            estado='pendiente',
            observaciones=f"Generada desde albarán {albaran.numero}",
            iva_porcentaje=albaran.iva_porcentaje,
            descuento_porcentaje=albaran.descuento_porcentaje
        )
        
        db.session.add(factura)
        db.session.flush()
        
        # Copiar líneas del albarán
        for linea_albaran in albaran.lineas:
            linea = FacturaCompraLinea(
                factura_compra_id=factura.id,
                producto_id=linea_albaran.producto_id,
                descripcion=linea_albaran.descripcion,
                cantidad=linea_albaran.cantidad,
                precio_unitario=linea_albaran.precio_unitario,
                descuento_porcentaje=linea_albaran.descuento_porcentaje
            )
            linea.calcular_importe()
            db.session.add(linea)
        
        factura.calcular_totales()
        db.session.commit()
        
        return factura
    
    @staticmethod
    def cambiar_estado(factura_id, nuevo_estado):
        """Cambiar el estado de una factura de compra"""
        factura = FacturaCompra.query.get(factura_id)
        if factura:
            factura.estado = nuevo_estado
            db.session.commit()
        return factura
