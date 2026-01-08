"""
Formulario para Configuración del Sistema
"""
from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length


class ConfiguracionForm(FlaskForm):
    """Formulario para editar la configuración del sistema"""
    nombre_empresa = StringField('Nombre de la Empresa', 
                                  validators=[DataRequired(), Length(min=3, max=200)])
    logo_empresa = FileField('Logo de la Empresa (para PDFs y Login)', 
                             validators=[FileAllowed(['jpg', 'jpeg', 'png'], 'Solo imágenes JPG/PNG')])
    icono_empresa = FileField('Icono de la Empresa (para barra de título)', 
                              validators=[FileAllowed(['jpg', 'jpeg', 'png', 'ico'], 'Solo imágenes JPG/PNG/ICO')])
    submit = SubmitField('Guardar Configuración')
