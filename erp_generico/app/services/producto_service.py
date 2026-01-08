from app import db
from app.models.producto import Producto
from sqlalchemy.exc import IntegrityError


class ProductoService:
    """Servicio para gestión de productos"""
    
    @staticmethod
    def obtener_todos(activos_solo=True, page=1, per_page=25):
        """Obtiene todos los productos con paginación"""
        query = Producto.query
        
        if activos_solo:
            query = query.filter_by(activo=True)
        
        return query.order_by(Producto.nombre).paginate(
            page=page, per_page=per_page, error_out=False
        )
    
    @staticmethod
    def obtener_por_id(producto_id):
        """Obtiene un producto por ID"""
        return Producto.query.get_or_404(producto_id)
    
    @staticmethod
    def buscar(termino):
        """Busca productos por código o nombre"""
        return Producto.query.filter(
            db.or_(
                Producto.codigo.contains(termino),
                Producto.nombre.contains(termino)
            )
        ).all()
    
    @staticmethod
    def crear(datos):
        """Crea un nuevo producto"""
        # Verificar si ya existe el código
        existe = Producto.query.filter_by(codigo=datos.get('codigo')).first()
        if existe:
            return None, "Ya existe un producto con ese código"
        
        try:
            producto = Producto(**datos)
            db.session.add(producto)
            db.session.commit()
            return producto, None
        except IntegrityError:
            db.session.rollback()
            return None, "Error al crear el producto"
    
    @staticmethod
    def actualizar(producto_id, datos):
        """Actualiza un producto existente"""
        producto = Producto.query.get(producto_id)
        if not producto:
            return None, "Producto no encontrado"
        
        # Si se cambia el código, verificar que no exista
        if 'codigo' in datos and datos['codigo'] != producto.codigo:
            existe = Producto.query.filter_by(codigo=datos['codigo']).first()
            if existe:
                return None, "Ya existe un producto con ese código"
        
        try:
            for key, value in datos.items():
                if hasattr(producto, key):
                    setattr(producto, key, value)
            
            db.session.commit()
            return producto, None
        except Exception as e:
            db.session.rollback()
            return None, f"Error al actualizar: {str(e)}"
    
    @staticmethod
    def eliminar(producto_id):
        """Elimina un producto"""
        producto = Producto.query.get(producto_id)
        if not producto:
            return False, "Producto no encontrado"
        
        try:
            db.session.delete(producto)
            db.session.commit()
            return True, None
        except Exception as e:
            db.session.rollback()
            return False, f"Error al eliminar: {str(e)}"
    
    @staticmethod
    def obtener_con_stock_bajo():
        """Obtiene productos con stock por debajo del mínimo"""
        return Producto.query.filter(
            Producto.tipo == Producto.TIPO_INVENTARIABLE,
            Producto.stock_actual < Producto.stock_minimo,
            Producto.activo == True
        ).all()
