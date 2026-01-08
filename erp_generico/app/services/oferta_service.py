"""
Servicio de gestión de Ofertas
"""
from datetime import datetime, timedelta
from app import db
from app.models.oferta import Oferta, OfertaLinea
from app.models.producto import Producto
from app.utils.helpers import generar_numero_documento


class OfertaService:
    """Servicio para operaciones CRUD de ofertas"""
    
    @staticmethod
    def obtener_todas(page=1, per_page=25, estado=None):
        """Obtiene todas las ofertas con paginación"""
        query = Oferta.query.order_by(Oferta.fecha.desc(), Oferta.numero.desc())
        if estado:
            query = query.filter_by(estado=estado)
        return query.paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def obtener_por_id(oferta_id):
        """Obtiene una oferta por su ID"""
        return Oferta.query.get(oferta_id)
    
    @staticmethod
    def buscar(termino, page=1, per_page=25):
        """Busca ofertas por número o cliente"""
        termino = f'%{termino}%'
        query = Oferta.query.join(Oferta.cliente).filter(
            db.or_(
                Oferta.numero.ilike(termino),
                Oferta.cliente.has(nombre=termino)
            )
        ).order_by(Oferta.fecha.desc())
        return query.paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def crear(datos_oferta, lineas_datos):
        """Crea una nueva oferta con sus líneas"""
        try:
            # Generar número de oferta
            numero = generar_numero_documento('OF', Oferta)
            
            # Crear oferta
            oferta = Oferta(
                numero=numero,
                fecha=datos_oferta.get('fecha', datetime.now().date()),
                fecha_validez=datos_oferta.get('fecha_validez'),
                cliente_id=datos_oferta['cliente_id'],
                estado=datos_oferta.get('estado', 'borrador'),
                descuento_porcentaje=datos_oferta.get('descuento_porcentaje', 0),
                iva_porcentaje=datos_oferta.get('iva_porcentaje', 21.0),
                observaciones=datos_oferta.get('observaciones')
            )
            
            db.session.add(oferta)
            db.session.flush()  # Para obtener el ID
            
            # Crear líneas
            for idx, linea_datos in enumerate(lineas_datos):
                producto = Producto.query.get(linea_datos['producto_id'])
                if not producto:
                    raise ValueError(f"Producto {linea_datos['producto_id']} no encontrado")
                
                linea = OfertaLinea(
                    oferta_id=oferta.id,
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
            oferta.calcular_totales()
            
            db.session.commit()
            return oferta
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def actualizar(oferta_id, datos_oferta, lineas_datos=None):
        """Actualiza una oferta existente"""
        try:
            oferta = Oferta.query.get(oferta_id)
            if not oferta:
                raise ValueError("Oferta no encontrada")
            
            # Actualizar datos de cabecera
            oferta.fecha = datos_oferta.get('fecha', oferta.fecha)
            oferta.fecha_validez = datos_oferta.get('fecha_validez', oferta.fecha_validez)
            oferta.cliente_id = datos_oferta.get('cliente_id', oferta.cliente_id)
            oferta.estado = datos_oferta.get('estado', oferta.estado)
            oferta.descuento_porcentaje = datos_oferta.get('descuento_porcentaje', oferta.descuento_porcentaje)
            oferta.iva_porcentaje = datos_oferta.get('iva_porcentaje', oferta.iva_porcentaje)
            oferta.observaciones = datos_oferta.get('observaciones', oferta.observaciones)
            oferta.fecha_modificacion = datetime.utcnow()
            
            # Si se proporcionan líneas, actualizar
            if lineas_datos is not None:
                # Eliminar líneas existentes
                OfertaLinea.query.filter_by(oferta_id=oferta.id).delete()
                
                # Crear nuevas líneas
                for idx, linea_datos in enumerate(lineas_datos):
                    producto = Producto.query.get(linea_datos['producto_id'])
                    if not producto:
                        raise ValueError(f"Producto {linea_datos['producto_id']} no encontrado")
                    
                    linea = OfertaLinea(
                        oferta_id=oferta.id,
                        producto_id=producto.id,
                        orden=idx + 1,
                        descripcion=linea_datos.get('descripcion', producto.nombre),
                        cantidad=linea_datos['cantidad'],
                        precio_unitario=linea_datos.get('precio_unitario', producto.precio),
                        descuento_porcentaje=linea_datos.get('descuento_porcentaje', 0)
                    )
                    linea.calcular_importe()
                    db.session.add(linea)
            
            # Recalcular totales
            db.session.flush()
            oferta.calcular_totales()
            
            db.session.commit()
            return oferta
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def eliminar(oferta_id):
        """Elimina una oferta"""
        try:
            oferta = Oferta.query.get(oferta_id)
            if not oferta:
                raise ValueError("Oferta no encontrada")
            
            # Verificar si tiene pedidos asociados
            if oferta.pedidos.count() > 0:
                raise ValueError("No se puede eliminar una oferta con pedidos asociados")
            
            db.session.delete(oferta)
            db.session.commit()
            return True
            
        except Exception as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def cambiar_estado(oferta_id, nuevo_estado):
        """Cambia el estado de una oferta"""
        try:
            oferta = Oferta.query.get(oferta_id)
            if not oferta:
                raise ValueError("Oferta no encontrada")
            
            estados_validos = ['borrador', 'enviada', 'aceptada', 'rechazada', 'caducada']
            if nuevo_estado not in estados_validos:
                raise ValueError(f"Estado no válido. Debe ser uno de: {', '.join(estados_validos)}")
            
            oferta.estado = nuevo_estado
            oferta.fecha_modificacion = datetime.utcnow()
            
            db.session.commit()
            return oferta
            
        except Exception as e:
            db.session.rollback()
            raise e
