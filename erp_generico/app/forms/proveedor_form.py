from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, BooleanField
from wtforms.validators import DataRequired, Email, Length, Optional
from app.utils.validators import CifNifValidator


class ProveedorForm(FlaskForm):
    """Formulario para crear/editar proveedores"""
    
    nombre = StringField('Nombre / Razón Social', validators=[
        DataRequired(message='El nombre es obligatorio'),
        Length(max=200, message='Máximo 200 caracteres')
    ])
    
    cif_nif = StringField('CIF/NIF', validators=[
        DataRequired(message='El CIF/NIF es obligatorio'),
        Length(max=20, message='Máximo 20 caracteres'),
        CifNifValidator()
    ])
    
    direccion = StringField('Dirección', validators=[
        Optional(),
        Length(max=255, message='Máximo 255 caracteres')
    ])
    
    codigo_postal = StringField('Código Postal', validators=[
        Optional(),
        Length(max=10, message='Máximo 10 caracteres')
    ])
    
    ciudad = StringField('Ciudad', validators=[
        Optional(),
        Length(max=100, message='Máximo 100 caracteres')
    ])
    
    pais = StringField('País', validators=[
        Optional(),
        Length(max=100, message='Máximo 100 caracteres')
    ], default='España')
    
    telefono = StringField('Teléfono', validators=[
        Optional(),
        Length(max=20, message='Máximo 20 caracteres')
    ])
    
    email = StringField('Email', validators=[
        DataRequired(message='El email es obligatorio'),
        Email(message='Email inválido'),
        Length(max=100, message='Máximo 100 caracteres')
    ])
    
    activo = BooleanField('Activo', default=True)
    
    notas = TextAreaField('Notas', validators=[Optional()])
