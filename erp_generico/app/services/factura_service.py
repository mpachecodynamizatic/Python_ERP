"""
Servicio de gestión de Facturas
"""
from datetime import datetime, timedelta
from app import db
from app.models.factura import Factura, FacturaLinea
from app.models.albaran import Albaran, AlbaranLinea
from app.models.pedido import Pedido
from app.models.producto import Producto
from app.utils.helpers import generar_numero_documento


class FacturaService:
    """Servicio para operaciones CRUD de facturas"""
    
    @staticmethod
    def obtener_todas(page=1, per_page=25, estado=None):
        """Obtiene todas las facturas con paginación"""
        query = Factura.query.order_by(Factura.fecha.desc(), Factura.numero.desc())
        if estado:
            query = query.filter_by(estado=estado)
        return query.paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def obtener_por_id(factura_id):
        """Obtiene una factura por su ID"""
        return Factura.query.get(factura_id)
    
    @staticmethod
    def buscar(termino, page=1, per_page=25):
        """Busca facturas por número o cliente"""
        termino = f'%{termino}%'
        query = Factura.query.join(Factura.cliente).filter(
            db.or_(
                Factura.numero.ilike(termino),
                Factura.cliente.has(nombre=termino)
            )
        ).order_by(Factura.fecha.desc())
        return query.paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def crear(datos_factura, lineas_datos):
        """Crea una nueva factura con sus líneas"""
        try:
            # Generar número de factura
            numero = generar_numero_documento('FA', Factura)
            
            # Crear factura
            factura = Factura(
                numero=numero,
                fecha=datos_factura.get('fecha', datetime.now().date()),
                fecha_vencimiento=datos_factura.get('fecha_vencimiento'),
                cliente_id=datos_factura['cliente_id'],
                pedido_id=datos_factura.get('pedido_id'),
                albaran_id=datos_factura.get('albaran_id'),
                estado=datos_factura.get('estado', 'emitida'),
                forma_pago=datos_factura.get('forma_pago'),
                descuento_porcentaje=datos_factura.get('descuento_porcentaje', 0),
                iva_porcentaje=datos_factura.get('iva_porcentaje', 21.0),
                observaciones=datos_factura.get('observaciones')
            )
            
            db.session.add(factura)
            db.session.flush()
            
            # Crear líneas
            for idx, linea_datos in enumerate(lineas_datos):
                producto = Producto.query.get(linea_datos['producto_id'])
                if not producto:
                    raise ValueError(f"Producto {linea_datos['producto_id']} no encontrado")
                
                linea = FacturaLinea(
                    factura_id=factura.id,
                    producto_id=producto.id,
                    albaran_linea_id=linea_datos.get('albaran_linea_id'),
                    orden=idx + 1,
                    descripcion=linea_datos.get('descripcion', producto.nombre),
                    cantidad=linea_datos['cantidad'],
                    precio_unitario=linea_datos.get('precio_unitario', producto.precio),
                    descuento_porcentaje=linea_datos.get('descuento_porcentaje', 0)
                )
                linea.calcular_importe()
                db.session.add(linea)
            
            # Calcular totales
            db.session.flush()
            factura.calcular_totales()
            
            db.session.commit()
            return factura
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def crear_desde_albaran(albaran_id, datos_adicionales=None):
        """Crea una factura a partir de un albarán"""
        try:
            albaran = Albaran.query.get(albaran_id)
            if not albaran:
                raise ValueError("Albarán no encontrado")
            
            if albaran.estado == 'facturado':
                raise ValueError("El albarán ya ha sido facturado")
            
            # Crear datos de la factura desde el albarán
            datos_factura = {
                'fecha': datetime.now().date(),
                'fecha_vencimiento': datetime.now().date() + timedelta(days=30),
                'cliente_id': albaran.cliente_id,
                'pedido_id': albaran.pedido_id,
                'albaran_id': albaran.id,
                'descuento_porcentaje': albaran.descuento_porcentaje,
                'iva_porcentaje': albaran.iva_porcentaje,
                'observaciones': albaran.observaciones
            }
            
            # Agregar datos adicionales si se proporcionan
            if datos_adicionales:
                datos_factura.update(datos_adicionales)
            
            # Crear líneas desde el albarán
            lineas_datos = []
            for linea_albaran in albaran.lineas:
                lineas_datos.append({
                    'producto_id': linea_albaran.producto_id,
                    'albaran_linea_id': linea_albaran.id,
                    'descripcion': linea_albaran.descripcion,
                    'cantidad': linea_albaran.cantidad,
                    'precio_unitario': linea_albaran.precio_unitario,
                    'descuento_porcentaje': linea_albaran.descuento_porcentaje
                })
            
            # Crear la factura
            factura = FacturaService.crear(datos_factura, lineas_datos)
            
            # Actualizar estado del albarán
            albaran.factura_id = factura.id
            albaran.estado = 'facturado'
            db.session.commit()
            
            return factura
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def crear_desde_pedido(pedido_id, datos_adicionales=None):
        """Crea una factura directamente desde un pedido (sin albarán)"""
        try:
            pedido = Pedido.query.get(pedido_id)
            if not pedido:
                raise ValueError("Pedido no encontrado")
            
            if pedido.estado == 'cancelado':
                raise ValueError("No se puede facturar un pedido cancelado")
            
            # Crear datos de la factura desde el pedido
            datos_factura = {
                'fecha': datetime.now().date(),
                'fecha_vencimiento': datetime.now().date() + timedelta(days=30),
                'cliente_id': pedido.cliente_id,
                'pedido_id': pedido.id,
                'descuento_porcentaje': pedido.descuento_porcentaje,
                'iva_porcentaje': pedido.iva_porcentaje,
                'observaciones': pedido.observaciones
            }
            
            # Agregar datos adicionales si se proporcionan
            if datos_adicionales:
                datos_factura.update(datos_adicionales)
            
            # Crear líneas desde el pedido
            lineas_datos = []
            for linea_pedido in pedido.lineas:
                lineas_datos.append({
                    'producto_id': linea_pedido.producto_id,
                    'descripcion': linea_pedido.descripcion,
                    'cantidad': linea_pedido.cantidad,
                    'precio_unitario': linea_pedido.precio_unitario,
                    'descuento_porcentaje': linea_pedido.descuento_porcentaje
                })
            
            # Crear la factura
            factura = FacturaService.crear(datos_factura, lineas_datos)
            
            return factura
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def actualizar(factura_id, datos_factura, lineas_datos=None):
        """Actualiza una factura existente"""
        try:
            factura = Factura.query.get(factura_id)
            if not factura:
                raise ValueError("Factura no encontrada")
            
            # Actualizar datos de cabecera
            factura.fecha = datos_factura.get('fecha', factura.fecha)
            factura.fecha_vencimiento = datos_factura.get('fecha_vencimiento', factura.fecha_vencimiento)
            factura.cliente_id = datos_factura.get('cliente_id', factura.cliente_id)
            factura.estado = datos_factura.get('estado', factura.estado)
            factura.forma_pago = datos_factura.get('forma_pago', factura.forma_pago)
            factura.descuento_porcentaje = datos_factura.get('descuento_porcentaje', factura.descuento_porcentaje)
            factura.iva_porcentaje = datos_factura.get('iva_porcentaje', factura.iva_porcentaje)
            factura.observaciones = datos_factura.get('observaciones', factura.observaciones)
            factura.fecha_modificacion = datetime.utcnow()
            
            # Si se proporcionan líneas, actualizar
            if lineas_datos is not None:
                FacturaLinea.query.filter_by(factura_id=factura.id).delete()
                
                for idx, linea_datos in enumerate(lineas_datos):
                    producto = Producto.query.get(linea_datos['producto_id'])
                    if not producto:
                        raise ValueError(f"Producto {linea_datos['producto_id']} no encontrado")
                    
                    linea = FacturaLinea(
                        factura_id=factura.id,
                        producto_id=producto.id,
                        orden=idx + 1,
                        descripcion=linea_datos.get('descripcion', producto.nombre),
                        cantidad=linea_datos['cantidad'],
                        precio_unitario=linea_datos.get('precio_unitario', producto.precio),
                        descuento_porcentaje=linea_datos.get('descuento_porcentaje', 0)
                    )
                    linea.calcular_importe()
                    db.session.add(linea)
            
            db.session.flush()
            factura.calcular_totales()
            
            db.session.commit()
            return factura
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def eliminar(factura_id):
        """Elimina una factura"""
        try:
            factura = Factura.query.get(factura_id)
            if not factura:
                raise ValueError("Factura no encontrada")
            
            if factura.total_pagado > 0:
                raise ValueError("No se puede eliminar una factura con pagos registrados")
            
            # Si tiene albarán asociado, actualizar su estado
            if factura.albaran_id:
                albaran = Albaran.query.get(factura.albaran_id)
                if albaran:
                    albaran.factura_id = None
                    albaran.estado = 'entregado'
            
            db.session.delete(factura)
            db.session.commit()
            return True
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def cambiar_estado(factura_id, nuevo_estado):
        """Cambia el estado de una factura"""
        try:
            factura = Factura.query.get(factura_id)
            if not factura:
                raise ValueError("Factura no encontrada")
            
            estados_validos = ['emitida', 'pagada', 'vencida', 'anulada']
            if nuevo_estado not in estados_validos:
                raise ValueError(f"Estado no válido. Debe ser uno de: {', '.join(estados_validos)}")
            
            factura.estado = nuevo_estado
            factura.fecha_modificacion = datetime.utcnow()
            
            db.session.commit()
            return factura
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def registrar_pago(factura_id, importe):
        """Registra un pago en una factura"""
        try:
            factura = Factura.query.get(factura_id)
            if not factura:
                raise ValueError("Factura no encontrada")
            
            if importe <= 0:
                raise ValueError("El importe debe ser mayor que 0")
            
            if factura.total_pagado + importe > factura.total:
                raise ValueError("El importe del pago supera el total de la factura")
            
            factura.total_pagado += importe
            
            # Actualizar estado si está completamente pagada
            if factura.total_pagado >= factura.total:
                factura.estado = 'pagada'
            
            factura.fecha_modificacion = datetime.utcnow()
            
            db.session.commit()
            return factura
            
        except Exception as e:
            db.session.rollback()
            raise e
