from app import db
from app.models.cliente import Cliente
from app.utils.validators import validar_cif_nif
from sqlalchemy.exc import IntegrityError


class ClienteService:
    """Servicio para gestión de clientes"""
    
    @staticmethod
    def obtener_todos(activos_solo=True, page=1, per_page=25):
        """Obtiene todos los clientes con paginación"""
        query = Cliente.query
        
        if activos_solo:
            query = query.filter_by(activo=True)
        
        return query.order_by(Cliente.nombre).paginate(
            page=page, per_page=per_page, error_out=False
        )
    
    @staticmethod
    def obtener_por_id(cliente_id):
        """Obtiene un cliente por ID"""
        return Cliente.query.get_or_404(cliente_id)
    
    @staticmethod
    def buscar(termino):
        """Busca clientes por nombre, CIF o email"""
        return Cliente.query.filter(
            db.or_(
                Cliente.nombre.contains(termino),
                Cliente.cif_nif.contains(termino),
                Cliente.email.contains(termino)
            )
        ).all()
    
    @staticmethod
    def crear(datos):
        """Crea un nuevo cliente"""
        # Validar CIF/NIF
        if not validar_cif_nif(datos.get('cif_nif')):
            return None, "CIF/NIF inválido"
        
        # Verificar si ya existe
        existe = Cliente.query.filter_by(cif_nif=datos.get('cif_nif')).first()
        if existe:
            return None, "Ya existe un cliente con ese CIF/NIF"
        
        try:
            cliente = Cliente(**datos)
            db.session.add(cliente)
            db.session.commit()
            return cliente, None
        except IntegrityError:
            db.session.rollback()
            return None, "Error al crear el cliente"
    
    @staticmethod
    def actualizar(cliente_id, datos):
        """Actualiza un cliente existente"""
        cliente = Cliente.query.get(cliente_id)
        if not cliente:
            return None, "Cliente no encontrado"
        
        # Si se cambia el CIF, verificar que no exista
        if 'cif_nif' in datos and datos['cif_nif'] != cliente.cif_nif:
            if not validar_cif_nif(datos['cif_nif']):
                return None, "CIF/NIF inválido"
            
            existe = Cliente.query.filter_by(cif_nif=datos['cif_nif']).first()
            if existe:
                return None, "Ya existe un cliente con ese CIF/NIF"
        
        try:
            for key, value in datos.items():
                if hasattr(cliente, key):
                    setattr(cliente, key, value)
            
            db.session.commit()
            return cliente, None
        except Exception as e:
            db.session.rollback()
            return None, f"Error al actualizar: {str(e)}"
    
    @staticmethod
    def eliminar(cliente_id):
        """Elimina un cliente si no tiene documentos asociados"""
        cliente = Cliente.query.get(cliente_id)
        if not cliente:
            return False, "Cliente no encontrado"
        
        try:
            db.session.delete(cliente)
            db.session.commit()
            return True, None
        except Exception as e:
            db.session.rollback()
            return False, f"Error al eliminar: {str(e)}"
