"""
Servicio de gestión de Albaranes
"""
from datetime import datetime
from app import db
from app.models.albaran import Albaran, AlbaranLinea
from app.models.pedido import Pedido, PedidoLinea
from app.models.producto import Producto
from app.utils.helpers import generar_numero_documento


class AlbaranService:
    """Servicio para operaciones CRUD de albaranes"""
    
    @staticmethod
    def obtener_todos(page=1, per_page=25, estado=None):
        """Obtiene todos los albaranes con paginación"""
        query = Albaran.query.order_by(Albaran.fecha.desc(), Albaran.numero.desc())
        if estado:
            query = query.filter_by(estado=estado)
        return query.paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def obtener_por_id(albaran_id):
        """Obtiene un albarán por su ID"""
        return Albaran.query.get(albaran_id)
    
    @staticmethod
    def buscar(termino, page=1, per_page=25):
        """Busca albaranes por número o cliente"""
        termino = f'%{termino}%'
        query = Albaran.query.join(Albaran.cliente).filter(
            db.or_(
                Albaran.numero.ilike(termino),
                Albaran.cliente.has(nombre=termino)
            )
        ).order_by(Albaran.fecha.desc())
        return query.paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def crear(datos_albaran, lineas_datos):
        """Crea un nuevo albarán con sus líneas"""
        try:
            # Generar número de albarán
            numero = generar_numero_documento('AL', Albaran)
            
            # Crear albarán
            albaran = Albaran(
                numero=numero,
                fecha=datos_albaran.get('fecha', datetime.now().date()),
                fecha_entrega=datos_albaran.get('fecha_entrega'),
                cliente_id=datos_albaran['cliente_id'],
                pedido_id=datos_albaran.get('pedido_id'),
                estado=datos_albaran.get('estado', 'pendiente'),
                descuento_porcentaje=datos_albaran.get('descuento_porcentaje', 0),
                iva_porcentaje=datos_albaran.get('iva_porcentaje', 21.0),
                direccion_entrega=datos_albaran.get('direccion_entrega'),
                codigo_postal_entrega=datos_albaran.get('codigo_postal_entrega'),
                ciudad_entrega=datos_albaran.get('ciudad_entrega'),
                observaciones=datos_albaran.get('observaciones')
            )
            
            db.session.add(albaran)
            db.session.flush()
            
            # Crear líneas
            for idx, linea_datos in enumerate(lineas_datos):
                producto = Producto.query.get(linea_datos['producto_id'])
                if not producto:
                    raise ValueError(f"Producto {linea_datos['producto_id']} no encontrado")
                
                linea = AlbaranLinea(
                    albaran_id=albaran.id,
                    producto_id=producto.id,
                    pedido_linea_id=linea_datos.get('pedido_linea_id'),
                    orden=idx + 1,
                    descripcion=linea_datos.get('descripcion', producto.nombre),
                    cantidad=linea_datos['cantidad'],
                    precio_unitario=linea_datos.get('precio_unitario', producto.precio),
                    descuento_porcentaje=linea_datos.get('descuento_porcentaje', 0)
                )
                linea.calcular_importe()
                db.session.add(linea)
                
                # Actualizar cantidad servida en pedido si existe
                if linea.pedido_linea_id:
                    pedido_linea = PedidoLinea.query.get(linea.pedido_linea_id)
                    if pedido_linea:
                        pedido_linea.cantidad_servida += linea.cantidad
            
            # Calcular totales
            db.session.flush()
            albaran.calcular_totales()
            
            db.session.commit()
            return albaran
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def crear_desde_pedido(pedido_id, datos_adicionales=None, lineas_seleccionadas=None):
        """Crea un albarán a partir de un pedido"""
        try:
            pedido = Pedido.query.get(pedido_id)
            if not pedido:
                raise ValueError("Pedido no encontrado")
            
            if pedido.estado == 'cancelado':
                raise ValueError("No se puede crear un albarán de un pedido cancelado")
            
            # Crear datos del albarán desde el pedido
            datos_albaran = {
                'fecha': datetime.now().date(),
                'cliente_id': pedido.cliente_id,
                'pedido_id': pedido.id,
                'descuento_porcentaje': pedido.descuento_porcentaje,
                'iva_porcentaje': pedido.iva_porcentaje,
                'direccion_entrega': pedido.direccion_entrega,
                'codigo_postal_entrega': pedido.codigo_postal_entrega,
                'ciudad_entrega': pedido.ciudad_entrega,
                'observaciones': pedido.observaciones
            }
            
            # Agregar datos adicionales si se proporcionan
            if datos_adicionales:
                datos_albaran.update(datos_adicionales)
            
            # Crear líneas desde el pedido
            lineas_datos = []
            for linea_pedido in pedido.lineas:
                # Si se especifican líneas, solo incluir las seleccionadas
                if lineas_seleccionadas and linea_pedido.id not in lineas_seleccionadas:
                    continue
                
                # Solo incluir si hay cantidad pendiente
                if linea_pedido.cantidad_pendiente > 0:
                    lineas_datos.append({
                        'producto_id': linea_pedido.producto_id,
                        'pedido_linea_id': linea_pedido.id,
                        'descripcion': linea_pedido.descripcion,
                        'cantidad': linea_pedido.cantidad_pendiente,
                        'precio_unitario': linea_pedido.precio_unitario,
                        'descuento_porcentaje': linea_pedido.descuento_porcentaje
                    })
            
            if not lineas_datos:
                raise ValueError("No hay líneas pendientes de servir en el pedido")
            
            # Crear el albarán
            albaran = AlbaranService.crear(datos_albaran, lineas_datos)
            
            # Actualizar estado del pedido si está completamente servido
            todas_servidas = all(linea.cantidad_pendiente == 0 for linea in pedido.lineas)
            if todas_servidas:
                pedido.estado = 'entregado'
                db.session.commit()
            
            return albaran
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def actualizar(albaran_id, datos_albaran, lineas_datos=None):
        """Actualiza un albarán existente"""
        try:
            albaran = Albaran.query.get(albaran_id)
            if not albaran:
                raise ValueError("Albarán no encontrado")
            
            # Actualizar datos de cabecera
            albaran.fecha = datos_albaran.get('fecha', albaran.fecha)
            albaran.fecha_entrega = datos_albaran.get('fecha_entrega', albaran.fecha_entrega)
            albaran.cliente_id = datos_albaran.get('cliente_id', albaran.cliente_id)
            albaran.estado = datos_albaran.get('estado', albaran.estado)
            albaran.descuento_porcentaje = datos_albaran.get('descuento_porcentaje', albaran.descuento_porcentaje)
            albaran.iva_porcentaje = datos_albaran.get('iva_porcentaje', albaran.iva_porcentaje)
            albaran.direccion_entrega = datos_albaran.get('direccion_entrega', albaran.direccion_entrega)
            albaran.codigo_postal_entrega = datos_albaran.get('codigo_postal_entrega', albaran.codigo_postal_entrega)
            albaran.ciudad_entrega = datos_albaran.get('ciudad_entrega', albaran.ciudad_entrega)
            albaran.observaciones = datos_albaran.get('observaciones', albaran.observaciones)
            albaran.fecha_modificacion = datetime.utcnow()
            
            # Si se proporcionan líneas, actualizar
            if lineas_datos is not None:
                AlbaranLinea.query.filter_by(albaran_id=albaran.id).delete()
                
                for idx, linea_datos in enumerate(lineas_datos):
                    producto = Producto.query.get(linea_datos['producto_id'])
                    if not producto:
                        raise ValueError(f"Producto {linea_datos['producto_id']} no encontrado")
                    
                    linea = AlbaranLinea(
                        albaran_id=albaran.id,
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
            albaran.calcular_totales()
            
            db.session.commit()
            return albaran
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def eliminar(albaran_id):
        """Elimina un albarán"""
        try:
            albaran = Albaran.query.get(albaran_id)
            if not albaran:
                raise ValueError("Albarán no encontrado")
            
            if albaran.facturas.count() > 0:
                raise ValueError("No se puede eliminar un albarán con facturas asociadas")
            
            db.session.delete(albaran)
            db.session.commit()
            return True
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def cambiar_estado(albaran_id, nuevo_estado):
        """Cambia el estado de un albarán"""
        try:
            albaran = Albaran.query.get(albaran_id)
            if not albaran:
                raise ValueError("Albarán no encontrado")
            
            estados_validos = ['pendiente', 'entregado', 'facturado']
            if nuevo_estado not in estados_validos:
                raise ValueError(f"Estado no válido. Debe ser uno de: {', '.join(estados_validos)}")
            
            albaran.estado = nuevo_estado
            albaran.fecha_modificacion = datetime.utcnow()
            
            db.session.commit()
            return albaran
            
        except Exception as e:
            db.session.rollback()
            raise e
