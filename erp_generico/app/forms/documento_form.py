"""
Formularios para documentos (Ofertas, Pedidos, Albaranes, Facturas)
"""
from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, DateField, TextAreaField, DecimalField, HiddenField
from wtforms.validators import DataRequired, Optional, NumberRange
from datetime import datetime


class OfertaForm(FlaskForm):
    """Formulario para crear/editar ofertas"""
    cliente_id = SelectField('Cliente', coerce=int, validators=[DataRequired(message='El cliente es obligatorio')])
    fecha = DateField('Fecha', format='%Y-%m-%d', default=datetime.now, validators=[DataRequired()])
    fecha_validez = DateField('Válida hasta', format='%Y-%m-%d', validators=[Optional()])
    estado = SelectField('Estado', choices=[
        ('borrador', 'Borrador'),
        ('enviada', 'Enviada'),
        ('aceptada', 'Aceptada'),
        ('rechazada', 'Rechazada'),
        ('caducada', 'Caducada')
    ], default='borrador')
    descuento_porcentaje = DecimalField('Descuento (%)', places=2, validators=[Optional(), NumberRange(min=0, max=100)])
    iva_porcentaje = DecimalField('IVA (%)', places=2, default=21.0, validators=[DataRequired(), NumberRange(min=0, max=100)])
    observaciones = TextAreaField('Observaciones', validators=[Optional()])


class PedidoForm(FlaskForm):
    """Formulario para crear/editar pedidos"""
    cliente_id = SelectField('Cliente', coerce=int, validators=[DataRequired(message='El cliente es obligatorio')])
    oferta_id = SelectField('Oferta origen', coerce=int, validators=[Optional()])
    fecha = DateField('Fecha', format='%Y-%m-%d', default=datetime.now, validators=[DataRequired()])
    fecha_entrega_prevista = DateField('Entrega prevista', format='%Y-%m-%d', validators=[Optional()])
    estado = SelectField('Estado', choices=[
        ('pendiente', 'Pendiente'),
        ('en_preparacion', 'En preparación'),
        ('enviado', 'Enviado'),
        ('entregado', 'Entregado'),
        ('cancelado', 'Cancelado')
    ], default='pendiente')
    direccion_entrega = StringField('Dirección de entrega', validators=[Optional()])
    codigo_postal_entrega = StringField('Código Postal', validators=[Optional()])
    ciudad_entrega = StringField('Ciudad', validators=[Optional()])
    descuento_porcentaje = DecimalField('Descuento (%)', places=2, validators=[Optional(), NumberRange(min=0, max=100)])
    iva_porcentaje = DecimalField('IVA (%)', places=2, default=21.0, validators=[DataRequired(), NumberRange(min=0, max=100)])
    observaciones = TextAreaField('Observaciones', validators=[Optional()])


class AlbaranForm(FlaskForm):
    """Formulario para crear/editar albaranes"""
    cliente_id = SelectField('Cliente', coerce=int, validators=[DataRequired(message='El cliente es obligatorio')])
    pedido_id = SelectField('Pedido origen', coerce=int, validators=[Optional()])
    fecha = DateField('Fecha', format='%Y-%m-%d', default=datetime.now, validators=[DataRequired()])
    fecha_entrega = DateField('Fecha de entrega', format='%Y-%m-%d', validators=[Optional()])
    estado = SelectField('Estado', choices=[
        ('pendiente', 'Pendiente'),
        ('entregado', 'Entregado'),
        ('facturado', 'Facturado')
    ], default='pendiente')
    direccion_entrega = StringField('Dirección de entrega', validators=[Optional()])
    codigo_postal_entrega = StringField('Código Postal', validators=[Optional()])
    ciudad_entrega = StringField('Ciudad', validators=[Optional()])
    descuento_porcentaje = DecimalField('Descuento (%)', places=2, validators=[Optional(), NumberRange(min=0, max=100)])
    iva_porcentaje = DecimalField('IVA (%)', places=2, default=21.0, validators=[DataRequired(), NumberRange(min=0, max=100)])
    observaciones = TextAreaField('Observaciones', validators=[Optional()])


class FacturaForm(FlaskForm):
    """Formulario para crear/editar facturas"""
    cliente_id = SelectField('Cliente', coerce=int, validators=[DataRequired(message='El cliente es obligatorio')])
    pedido_id = SelectField('Pedido origen', coerce=int, validators=[Optional()])
    albaran_id = SelectField('Albarán origen', coerce=int, validators=[Optional()])
    fecha = DateField('Fecha', format='%Y-%m-%d', default=datetime.now, validators=[DataRequired()])
    fecha_vencimiento = DateField('Fecha vencimiento', format='%Y-%m-%d', validators=[Optional()])
    estado = SelectField('Estado', choices=[
        ('emitida', 'Emitida'),
        ('pagada', 'Pagada'),
        ('vencida', 'Vencida'),
        ('anulada', 'Anulada')
    ], default='emitida')
    forma_pago = SelectField('Forma de pago', choices=[
        ('', 'Seleccione...'),
        ('contado', 'Contado'),
        ('transferencia', 'Transferencia'),
        ('tarjeta', 'Tarjeta'),
        ('cheque', 'Cheque'),
        ('pagare', 'Pagaré')
    ], validators=[Optional()])
    descuento_porcentaje = DecimalField('Descuento (%)', places=2, validators=[Optional(), NumberRange(min=0, max=100)])
    iva_porcentaje = DecimalField('IVA (%)', places=2, default=21.0, validators=[DataRequired(), NumberRange(min=0, max=100)])
    observaciones = TextAreaField('Observaciones', validators=[Optional()])


class DocumentoLineaForm(FlaskForm):
    """Formulario para líneas de documento (usado dinámicamente con JavaScript)"""
    producto_id = SelectField('Producto', coerce=int, validators=[DataRequired()])
    descripcion = StringField('Descripción', validators=[DataRequired()])
    cantidad = DecimalField('Cantidad', places=2, default=1, validators=[DataRequired(), NumberRange(min=0.01)])
    precio_unitario = DecimalField('Precio', places=2, validators=[DataRequired(), NumberRange(min=0)])
    descuento_porcentaje = DecimalField('Dto. %', places=2, default=0, validators=[Optional(), NumberRange(min=0, max=100)])
