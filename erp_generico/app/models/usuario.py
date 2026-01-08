from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db


class Usuario(UserMixin, db.Model):
    """Modelo de Usuario para autenticación y autorización"""
    
    __tablename__ = 'usuarios'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    nombre = db.Column(db.String(100), nullable=False)
    apellidos = db.Column(db.String(100))
    telefono = db.Column(db.String(20))
    
    # Roles y permisos
    rol = db.Column(db.String(20), nullable=False, default='usuario')  # admin, gerente, usuario, vendedor
    activo = db.Column(db.Boolean, default=True, nullable=False)
    
    # Fechas
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    fecha_actualizacion = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    ultimo_acceso = db.Column(db.DateTime)
    
    # Notas
    notas = db.Column(db.Text)
    
    def __repr__(self):
        return f'<Usuario {self.username}>'
    
    def set_password(self, password):
        """Establece el hash de la contraseña"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verifica si la contraseña es correcta"""
        return check_password_hash(self.password_hash, password)
    
    def actualizar_ultimo_acceso(self):
        """Actualiza la fecha del último acceso"""
        self.ultimo_acceso = datetime.utcnow()
        db.session.commit()
    
    def es_admin(self):
        """Verifica si el usuario es administrador"""
        return self.rol == 'admin'
    
    def es_gerente(self):
        """Verifica si el usuario es gerente o admin"""
        return self.rol in ['admin', 'gerente']
    
    def puede_eliminar(self):
        """Verifica si el usuario puede eliminar registros"""
        return self.rol in ['admin', 'gerente']
    
    def puede_editar(self):
        """Verifica si el usuario puede editar registros"""
        return self.rol in ['admin', 'gerente', 'vendedor']
    
    def to_dict(self):
        """Convierte el objeto a diccionario"""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'nombre': self.nombre,
            'apellidos': self.apellidos,
            'telefono': self.telefono,
            'rol': self.rol,
            'activo': self.activo,
            'fecha_creacion': self.fecha_creacion.isoformat() if self.fecha_creacion else None,
            'ultimo_acceso': self.ultimo_acceso.isoformat() if self.ultimo_acceso else None
        }
