from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SelectField, TextAreaField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError, Optional
from app.models.usuario import Usuario


class LoginForm(FlaskForm):
    """Formulario de inicio de sesión"""
    username = StringField('Usuario', validators=[DataRequired(), Length(min=3, max=80)])
    password = PasswordField('Contraseña', validators=[DataRequired()])
    remember_me = BooleanField('Recordarme')


class RegistroForm(FlaskForm):
    """Formulario de registro de usuarios"""
    username = StringField('Usuario', validators=[
        DataRequired(),
        Length(min=3, max=80, message='El usuario debe tener entre 3 y 80 caracteres')
    ])
    email = StringField('Email', validators=[
        DataRequired(),
        Email(message='Email inválido')
    ])
    nombre = StringField('Nombre', validators=[
        DataRequired(),
        Length(max=100)
    ])
    apellidos = StringField('Apellidos', validators=[
        Optional(),
        Length(max=100)
    ])
    telefono = StringField('Teléfono', validators=[
        Optional(),
        Length(max=20)
    ])
    password = PasswordField('Contraseña', validators=[
        DataRequired(),
        Length(min=6, message='La contraseña debe tener al menos 6 caracteres')
    ])
    password2 = PasswordField('Confirmar Contraseña', validators=[
        DataRequired(),
        EqualTo('password', message='Las contraseñas deben coincidir')
    ])
    rol = SelectField('Rol', choices=[
        ('usuario', 'Usuario'),
        ('vendedor', 'Vendedor'),
        ('gerente', 'Gerente'),
        ('admin', 'Administrador')
    ], validators=[DataRequired()])
    
    def validate_username(self, username):
        """Valida que el username no exista"""
        usuario = Usuario.query.filter_by(username=username.data).first()
        if usuario:
            raise ValidationError('Este nombre de usuario ya está en uso. Por favor, elige otro.')
    
    def validate_email(self, email):
        """Valida que el email no exista"""
        usuario = Usuario.query.filter_by(email=email.data).first()
        if usuario:
            raise ValidationError('Este email ya está registrado.')


class EditarUsuarioForm(FlaskForm):
    """Formulario para editar usuarios"""
    username = StringField('Usuario', validators=[
        DataRequired(),
        Length(min=3, max=80)
    ])
    email = StringField('Email', validators=[
        DataRequired(),
        Email()
    ])
    nombre = StringField('Nombre', validators=[
        DataRequired(),
        Length(max=100)
    ])
    apellidos = StringField('Apellidos', validators=[
        Optional(),
        Length(max=100)
    ])
    telefono = StringField('Teléfono', validators=[
        Optional(),
        Length(max=20)
    ])
    rol = SelectField('Rol', choices=[
        ('usuario', 'Usuario'),
        ('vendedor', 'Vendedor'),
        ('gerente', 'Gerente'),
        ('admin', 'Administrador')
    ], validators=[DataRequired()])
    activo = BooleanField('Usuario Activo')
    notas = TextAreaField('Notas', validators=[Optional()])
    
    def __init__(self, usuario_original, *args, **kwargs):
        super(EditarUsuarioForm, self).__init__(*args, **kwargs)
        self.usuario_original = usuario_original
    
    def validate_username(self, username):
        """Valida que el username no exista (excepto el actual)"""
        if username.data != self.usuario_original.username:
            usuario = Usuario.query.filter_by(username=username.data).first()
            if usuario:
                raise ValidationError('Este nombre de usuario ya está en uso.')
    
    def validate_email(self, email):
        """Valida que el email no exista (excepto el actual)"""
        if email.data != self.usuario_original.email:
            usuario = Usuario.query.filter_by(email=email.data).first()
            if usuario:
                raise ValidationError('Este email ya está registrado.')


class CambiarPasswordForm(FlaskForm):
    """Formulario para cambiar contraseña"""
    password_actual = PasswordField('Contraseña Actual', validators=[DataRequired()])
    password_nueva = PasswordField('Nueva Contraseña', validators=[
        DataRequired(),
        Length(min=6, message='La contraseña debe tener al menos 6 caracteres')
    ])
    password_nueva2 = PasswordField('Confirmar Nueva Contraseña', validators=[
        DataRequired(),
        EqualTo('password_nueva', message='Las contraseñas deben coincidir')
    ])
