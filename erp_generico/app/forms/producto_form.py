from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, DecimalField, IntegerField, BooleanField
from wtforms.validators import DataRequired, Length, Optional, NumberRange
from app.utils.constants import TIPOS_PRODUCTO


class ProductoForm(FlaskForm):
    """Formulario para crear/editar productos"""
    
    codigo = StringField('Código', validators=[
        DataRequired(message='El código es obligatorio'),
        Length(max=50, message='Máximo 50 caracteres')
    ])
    
    nombre = StringField('Nombre', validators=[
        DataRequired(message='El nombre es obligatorio'),
        Length(max=200, message='Máximo 200 caracteres')
    ])
    
    descripcion = TextAreaField('Descripción', validators=[Optional()])
    
    tipo = SelectField('Tipo', choices=TIPOS_PRODUCTO, validators=[
        DataRequired(message='El tipo es obligatorio')
    ])
    
    precio = DecimalField('Precio', places=2, validators=[
        DataRequired(message='El precio es obligatorio'),
        NumberRange(min=0, message='El precio debe ser mayor o igual a 0')
    ])
    
    stock_actual = IntegerField('Stock Actual', validators=[
        Optional(),
        NumberRange(min=0, message='El stock debe ser mayor o igual a 0')
    ], default=0)
    
    stock_minimo = IntegerField('Stock Mínimo', validators=[
        Optional(),
        NumberRange(min=0, message='El stock mínimo debe ser mayor o igual a 0')
    ], default=0)
    
    activo = BooleanField('Activo', default=True)
