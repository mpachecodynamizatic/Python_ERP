from app import db
from app.models.proveedor import Proveedor
from app.utils.validators import validar_cif_nif
from sqlalchemy.exc import IntegrityError


class ProveedorService:
    """Servicio para gestión de proveedores"""
    
    @staticmethod
    def obtener_todos(activos_solo=True, page=1, per_page=25):
        """Obtiene todos los proveedores con paginación"""
        query = Proveedor.query
        
        if activos_solo:
            query = query.filter_by(activo=True)
        
        return query.order_by(Proveedor.nombre).paginate(
            page=page, per_page=per_page, error_out=False
        )
    
    @staticmethod
    def obtener_por_id(proveedor_id):
        """Obtiene un proveedor por ID"""
        return Proveedor.query.get_or_404(proveedor_id)
    
    @staticmethod
    def buscar(termino):
        """Busca proveedores por nombre, CIF o email"""
        return Proveedor.query.filter(
            db.or_(
                Proveedor.nombre.contains(termino),
                Proveedor.cif_nif.contains(termino),
                Proveedor.email.contains(termino)
            )
        ).all()
    
    @staticmethod
    def crear(datos):
        """Crea un nuevo proveedor"""
        # Validar CIF/NIF
        if not validar_cif_nif(datos.get('cif_nif')):
            return None, "CIF/NIF inválido"
        
        # Verificar si ya existe
        existe = Proveedor.query.filter_by(cif_nif=datos.get('cif_nif')).first()
        if existe:
            return None, "Ya existe un proveedor con ese CIF/NIF"
        
        try:
            proveedor = Proveedor(**datos)
            db.session.add(proveedor)
            db.session.commit()
            return proveedor, None
        except IntegrityError:
            db.session.rollback()
            return None, "Error al crear el proveedor"
    
    @staticmethod
    def actualizar(proveedor_id, datos):
        """Actualiza un proveedor existente"""
        proveedor = Proveedor.query.get(proveedor_id)
        if not proveedor:
            return None, "Proveedor no encontrado"
        
        # Si se cambia el CIF, verificar que no exista
        if 'cif_nif' in datos and datos['cif_nif'] != proveedor.cif_nif:
            if not validar_cif_nif(datos['cif_nif']):
                return None, "CIF/NIF inválido"
            
            existe = Proveedor.query.filter_by(cif_nif=datos['cif_nif']).first()
            if existe:
                return None, "Ya existe un proveedor con ese CIF/NIF"
        
        try:
            for key, value in datos.items():
                if hasattr(proveedor, key):
                    setattr(proveedor, key, value)
            
            db.session.commit()
            return proveedor, None
        except Exception as e:
            db.session.rollback()
            return None, f"Error al actualizar: {str(e)}"
    
    @staticmethod
    def eliminar(proveedor_id):
        """Elimina un proveedor si no tiene pedidos asociados"""
        proveedor = Proveedor.query.get(proveedor_id)
        if not proveedor:
            return False, "Proveedor no encontrado"
        
        try:
            db.session.delete(proveedor)
            db.session.commit()
            return True, None
        except Exception as e:
            db.session.rollback()
            return False, f"Error al eliminar: {str(e)}"
