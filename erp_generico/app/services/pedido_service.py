"""
Servicio de gestión de Pedidos
"""
from datetime import datetime, timedelta
from app import db
from app.models.pedido import Pedido, PedidoLinea
from app.models.oferta import Oferta, OfertaLinea
from app.models.producto import Producto
from app.utils.helpers import generar_numero_documento


class PedidoService:
    """Servicio para operaciones CRUD de pedidos"""
    
    @staticmethod
    def obtener_todos(page=1, per_page=25, estado=None):
        """Obtiene todos los pedidos con paginación"""
        query = Pedido.query.order_by(Pedido.fecha.desc(), Pedido.numero.desc())
        if estado:
            query = query.filter_by(estado=estado)
        return query.paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def obtener_por_id(pedido_id):
        """Obtiene un pedido por su ID"""
        return Pedido.query.get(pedido_id)
    
    @staticmethod
    def buscar(termino, page=1, per_page=25):
        """Busca pedidos por número o cliente"""
        termino = f'%{termino}%'
        query = Pedido.query.join(Pedido.cliente).filter(
            db.or_(
                Pedido.numero.ilike(termino),
                Pedido.cliente.has(nombre=termino)
            )
        ).order_by(Pedido.fecha.desc())
        return query.paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def crear(datos_pedido, lineas_datos):
        """Crea un nuevo pedido con sus líneas"""
        try:
            # Generar número de pedido
            numero = generar_numero_documento('PV', Pedido)
            
            # Crear pedido
            pedido = Pedido(
                numero=numero,
                fecha=datos_pedido.get('fecha', datetime.now().date()),
                fecha_entrega_prevista=datos_pedido.get('fecha_entrega_prevista'),
                cliente_id=datos_pedido['cliente_id'],
                oferta_id=datos_pedido.get('oferta_id'),
                estado=datos_pedido.get('estado', 'pendiente'),
                descuento_porcentaje=datos_pedido.get('descuento_porcentaje', 0),
                iva_porcentaje=datos_pedido.get('iva_porcentaje', 21.0),
                direccion_entrega=datos_pedido.get('direccion_entrega'),
                codigo_postal_entrega=datos_pedido.get('codigo_postal_entrega'),
                ciudad_entrega=datos_pedido.get('ciudad_entrega'),
                observaciones=datos_pedido.get('observaciones')
            )
            
            db.session.add(pedido)
            db.session.flush()
            
            # Crear líneas
            for idx, linea_datos in enumerate(lineas_datos):
                producto = Producto.query.get(linea_datos['producto_id'])
                if not producto:
                    raise ValueError(f"Producto {linea_datos['producto_id']} no encontrado")
                
                linea = PedidoLinea(
                    pedido_id=pedido.id,
                    producto_id=producto.id,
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
            pedido.calcular_totales()
            
            db.session.commit()
            return pedido
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def crear_desde_oferta(oferta_id, datos_adicionales=None):
        """Crea un pedido a partir de una oferta y elimina la oferta"""
        try:
            oferta = Oferta.query.get(oferta_id)
            if not oferta:
                raise ValueError("Oferta no encontrada")
            
            if oferta.estado != 'aceptada':
                raise ValueError("Solo se pueden convertir ofertas aceptadas")
            
            # Guardar datos de la oferta antes de eliminarla
            cliente_id = oferta.cliente_id
            descuento_porcentaje = oferta.descuento_porcentaje
            iva_porcentaje = oferta.iva_porcentaje
            observaciones = oferta.observaciones
            numero_oferta = oferta.numero
            
            # Guardar líneas de la oferta
            lineas_datos = []
            for linea_oferta in oferta.lineas:
                lineas_datos.append({
                    'producto_id': linea_oferta.producto_id,
                    'descripcion': linea_oferta.descripcion,
                    'cantidad': linea_oferta.cantidad,
                    'precio_unitario': linea_oferta.precio_unitario,
                    'descuento_porcentaje': linea_oferta.descuento_porcentaje
                })
            
            # Eliminar la oferta (esto también eliminará las líneas por la cascada)
            db.session.delete(oferta)
            db.session.flush()
            
            # Crear datos del pedido desde la oferta
            datos_pedido = {
                'fecha': datetime.now().date(),
                'cliente_id': cliente_id,
                'oferta_id': None,  # Ya no hay referencia a la oferta
                'descuento_porcentaje': descuento_porcentaje,
                'iva_porcentaje': iva_porcentaje,
                'observaciones': f'Convertido desde oferta {numero_oferta}. {observaciones or ""}'
            }
            
            # Agregar datos adicionales si se proporcionan
            if datos_adicionales:
                datos_pedido.update(datos_adicionales)
            
            # Crear el pedido
            pedido = PedidoService.crear(datos_pedido, lineas_datos)
            
            db.session.commit()
            return pedido
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def actualizar(pedido_id, datos_pedido, lineas_datos=None):
        """Actualiza un pedido existente"""
        try:
            pedido = Pedido.query.get(pedido_id)
            if not pedido:
                raise ValueError("Pedido no encontrado")
            
            # Actualizar datos de cabecera
            pedido.fecha = datos_pedido.get('fecha', pedido.fecha)
            pedido.fecha_entrega_prevista = datos_pedido.get('fecha_entrega_prevista', pedido.fecha_entrega_prevista)
            pedido.cliente_id = datos_pedido.get('cliente_id', pedido.cliente_id)
            pedido.estado = datos_pedido.get('estado', pedido.estado)
            pedido.descuento_porcentaje = datos_pedido.get('descuento_porcentaje', pedido.descuento_porcentaje)
            pedido.iva_porcentaje = datos_pedido.get('iva_porcentaje', pedido.iva_porcentaje)
            pedido.direccion_entrega = datos_pedido.get('direccion_entrega', pedido.direccion_entrega)
            pedido.codigo_postal_entrega = datos_pedido.get('codigo_postal_entrega', pedido.codigo_postal_entrega)
            pedido.ciudad_entrega = datos_pedido.get('ciudad_entrega', pedido.ciudad_entrega)
            pedido.observaciones = datos_pedido.get('observaciones', pedido.observaciones)
            pedido.fecha_modificacion = datetime.utcnow()
            
            # Si se proporcionan líneas, actualizar
            if lineas_datos is not None:
                PedidoLinea.query.filter_by(pedido_id=pedido.id).delete()
                
                for idx, linea_datos in enumerate(lineas_datos):
                    producto = Producto.query.get(linea_datos['producto_id'])
                    if not producto:
                        raise ValueError(f"Producto {linea_datos['producto_id']} no encontrado")
                    
                    linea = PedidoLinea(
                        pedido_id=pedido.id,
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
            pedido.calcular_totales()
            
            db.session.commit()
            return pedido
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def eliminar(pedido_id):
        """Elimina un pedido"""
        try:
            pedido = Pedido.query.get(pedido_id)
            if not pedido:
                raise ValueError("Pedido no encontrado")
            
            if pedido.albaranes.count() > 0:
                raise ValueError("No se puede eliminar un pedido con albaranes asociados")
            
            db.session.delete(pedido)
            db.session.commit()
            return True
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def cambiar_estado(pedido_id, nuevo_estado):
        """Cambia el estado de un pedido"""
        try:
            pedido = Pedido.query.get(pedido_id)
            if not pedido:
                raise ValueError("Pedido no encontrado")
            
            estados_validos = ['pendiente', 'en_preparacion', 'enviado', 'entregado', 'cancelado']
            if nuevo_estado not in estados_validos:
                raise ValueError(f"Estado no válido. Debe ser uno de: {', '.join(estados_validos)}")
            
            pedido.estado = nuevo_estado
            pedido.fecha_modificacion = datetime.utcnow()
            
            db.session.commit()
            return pedido
            
        except Exception as e:
            db.session.rollback()
            raise e
