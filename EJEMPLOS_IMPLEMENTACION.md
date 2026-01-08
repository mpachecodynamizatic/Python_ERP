# EJEMPLOS DE IMPLEMENTACIÓN - ERP GENÉRICO

Este documento proporciona ejemplos de código para facilitar la implementación del ERP.

---

## 1. ESTRUCTURA DE ARCHIVOS

```
erp_generico/
├── requirements.txt
├── config.py
├── run.py
└── app/
    ├── __init__.py
    ├── models/
    ├── services/
    ├── controllers/
    ├── forms/
    ├── templates/
    ├── static/
    └── utils/
```

---

## 2. ARCHIVO: requirements.txt

```txt
Flask==3.0.0
Flask-SQLAlchemy==3.0.5
Flask-WTF==1.2.1
Flask-Migrate==4.0.5
WTForms==3.1.1
ReportLab==4.0.7
python-dateutil==2.8.2
email-validator==2.1.0
```

---

## 3. ARCHIVO: config.py

```python
import os
from datetime import timedelta

class Config:
    """Configuración base de la aplicación"""
    
    # Secret key para sesiones y CSRF
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production-2026'
    
    # Base de datos SQLite
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///erp.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configuración de paginación
    ITEMS_PER_PAGE = 25
    
    # IVA por defecto (21%)
    IVA_DEFECTO = 21.0
    
    # Configuración de empresa
    EMPRESA_NOMBRE = "Mi Empresa S.L."
    EMPRESA_CIF = "B12345678"
    EMPRESA_DIRECCION = "Calle Ejemplo, 123"
    EMPRESA_CIUDAD = "Madrid"
    EMPRESA_CP = "28001"
    EMPRESA_TELEFONO = "912345678"
    EMPRESA_EMAIL = "info@miempresa.com"
    EMPRESA_WEB = "www.miempresa.com"
    
    # Configuración de documentos
    FACTURAS_SERIE_DEFECTO = "A"
    FACTURAS_VENCIMIENTO_DIAS = 30
    OFERTAS_VALIDEZ_DIAS = 15
    
    # Alertas de stock
    ALERTAS_STOCK_ACTIVAS = True


class DevelopmentConfig(Config):
    """Configuración para desarrollo"""
    DEBUG = True


class ProductionConfig(Config):
    """Configuración para producción"""
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')


# Configuración por defecto
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
```

---

## 4. ARCHIVO: run.py

```python
import os
from app import create_app

# Determinar el entorno
config_name = os.getenv('FLASK_ENV', 'development')

# Crear la aplicación
app = create_app(config_name)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
```

---

## 5. ARCHIVO: app/__init__.py

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import config

# Inicializar extensiones
db = SQLAlchemy()
migrate = Migrate()


def create_app(config_name='default'):
    """Factory para crear la aplicación Flask"""
    
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Inicializar extensiones con la app
    db.init_app(app)
    migrate.init_app(app, db)
    
    # Registrar blueprints
    from app.controllers import main, clientes, proveedores, productos, \
        ofertas, pedidos, albaranes, facturas
    
    app.register_blueprint(main.bp)
    app.register_blueprint(clientes.bp)
    app.register_blueprint(proveedores.bp)
    app.register_blueprint(productos.bp)
    app.register_blueprint(ofertas.bp)
    app.register_blueprint(pedidos.bp)
    app.register_blueprint(albaranes.bp)
    app.register_blueprint(facturas.bp)
    
    # Filtros personalizados para Jinja2
    from app.utils.helpers import format_currency, format_date
    app.jinja_env.filters['currency'] = format_currency
    app.jinja_env.filters['date'] = format_date
    
    return app
```

---

## 6. EJEMPLO: app/models/cliente.py

```python
from app import db
from datetime import datetime


class Cliente(db.Model):
    """Modelo de Cliente"""
    
    __tablename__ = 'clientes'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(200), nullable=False)
    cif_nif = db.Column(db.String(20), nullable=False, unique=True)
    direccion = db.Column(db.String(255))
    codigo_postal = db.Column(db.String(10))
    ciudad = db.Column(db.String(100))
    pais = db.Column(db.String(100), default='España')
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(100), nullable=False)
    activo = db.Column(db.Boolean, default=True)
    fecha_alta = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_modificacion = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    notas = db.Column(db.Text)
    
    # Relaciones
    ofertas = db.relationship('Oferta', backref='cliente', lazy='dynamic')
    pedidos = db.relationship('PedidoVenta', backref='cliente', lazy='dynamic')
    albaranes = db.relationship('Albaran', backref='cliente', lazy='dynamic')
    facturas = db.relationship('Factura', backref='cliente', lazy='dynamic')
    
    def __repr__(self):
        return f'<Cliente {self.nombre}>'
    
    def to_dict(self):
        """Convierte el objeto a diccionario"""
        return {
            'id': self.id,
            'nombre': self.nombre,
            'cif_nif': self.cif_nif,
            'direccion': self.direccion,
            'ciudad': self.ciudad,
            'telefono': self.telefono,
            'email': self.email,
            'activo': self.activo
        }
```

---

## 7. EJEMPLO: app/models/producto.py

```python
from app import db
from datetime import datetime


class Producto(db.Model):
    """Modelo de Producto"""
    
    __tablename__ = 'productos'
    
    TIPO_INVENTARIABLE = 'inventariable'
    TIPO_SERVICIO = 'servicio'
    
    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(50), nullable=False, unique=True)
    nombre = db.Column(db.String(200), nullable=False)
    descripcion = db.Column(db.Text)
    tipo = db.Column(db.String(20), nullable=False, default=TIPO_INVENTARIABLE)
    precio = db.Column(db.Numeric(10, 2), nullable=False)
    stock_actual = db.Column(db.Integer, default=0)
    stock_minimo = db.Column(db.Integer, default=0)
    activo = db.Column(db.Boolean, default=True)
    fecha_alta = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_modificacion = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relaciones
    movimientos = db.relationship('MovimientoStock', backref='producto', lazy='dynamic')
    
    def __repr__(self):
        return f'<Producto {self.codigo} - {self.nombre}>'
    
    @property
    def es_inventariable(self):
        return self.tipo == self.TIPO_INVENTARIABLE
    
    @property
    def es_servicio(self):
        return self.tipo == self.TIPO_SERVICIO
    
    @property
    def stock_bajo_minimo(self):
        """Retorna True si el stock está por debajo del mínimo"""
        if self.es_inventariable:
            return self.stock_actual < self.stock_minimo
        return False
    
    def actualizar_stock(self, cantidad, tipo='ajuste', motivo=None, documento_tipo=None, documento_id=None):
        """Actualiza el stock del producto y registra el movimiento"""
        if not self.es_inventariable:
            return False
        
        from app.models.movimiento_stock import MovimientoStock
        
        stock_anterior = self.stock_actual
        self.stock_actual += cantidad
        
        # Crear movimiento
        movimiento = MovimientoStock(
            producto_id=self.id,
            tipo=tipo,
            cantidad=abs(cantidad),
            stock_anterior=stock_anterior,
            stock_nuevo=self.stock_actual,
            motivo=motivo,
            documento_tipo=documento_tipo,
            documento_id=documento_id
        )
        
        db.session.add(movimiento)
        return True
    
    def to_dict(self):
        return {
            'id': self.id,
            'codigo': self.codigo,
            'nombre': self.nombre,
            'tipo': self.tipo,
            'precio': float(self.precio),
            'stock_actual': self.stock_actual,
            'stock_minimo': self.stock_minimo,
            'stock_bajo_minimo': self.stock_bajo_minimo
        }
```

---

## 8. EJEMPLO: app/services/cliente_service.py

```python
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
        
        # Verificar si tiene documentos asociados
        if cliente.ofertas.count() > 0 or cliente.pedidos.count() > 0 or \
           cliente.albaranes.count() > 0 or cliente.facturas.count() > 0:
            return False, "No se puede eliminar: el cliente tiene documentos asociados"
        
        try:
            db.session.delete(cliente)
            db.session.commit()
            return True, None
        except Exception as e:
            db.session.rollback()
            return False, f"Error al eliminar: {str(e)}"
    
    @staticmethod
    def obtener_historial_documentos(cliente_id):
        """Obtiene el historial de documentos del cliente"""
        cliente = Cliente.query.get_or_404(cliente_id)
        
        return {
            'ofertas': cliente.ofertas.order_by('fecha desc').all(),
            'pedidos': cliente.pedidos.order_by('fecha desc').all(),
            'albaranes': cliente.albaranes.order_by('fecha desc').all(),
            'facturas': cliente.facturas.order_by('fecha desc').all()
        }
```

---

## 9. EJEMPLO: app/forms/cliente_form.py

```python
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, BooleanField
from wtforms.validators import DataRequired, Email, Length, Optional
from app.utils.validators import CifNifValidator


class ClienteForm(FlaskForm):
    """Formulario para crear/editar clientes"""
    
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
```

---

## 10. EJEMPLO: app/controllers/clientes.py

```python
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.services.cliente_service import ClienteService
from app.forms.cliente_form import ClienteForm

bp = Blueprint('clientes', __name__, url_prefix='/clientes')


@bp.route('/')
def lista():
    """Lista de clientes"""
    page = request.args.get('page', 1, type=int)
    busqueda = request.args.get('q', '')
    
    if busqueda:
        clientes = ClienteService.buscar(busqueda)
        pagination = None
    else:
        pagination = ClienteService.obtener_todos(page=page)
        clientes = pagination.items
    
    return render_template('clientes/lista.html', 
                          clientes=clientes, 
                          pagination=pagination,
                          busqueda=busqueda)


@bp.route('/crear', methods=['GET', 'POST'])
def crear():
    """Crear nuevo cliente"""
    form = ClienteForm()
    
    if form.validate_on_submit():
        datos = {
            'nombre': form.nombre.data,
            'cif_nif': form.cif_nif.data,
            'direccion': form.direccion.data,
            'codigo_postal': form.codigo_postal.data,
            'ciudad': form.ciudad.data,
            'pais': form.pais.data,
            'telefono': form.telefono.data,
            'email': form.email.data,
            'activo': form.activo.data,
            'notas': form.notas.data
        }
        
        cliente, error = ClienteService.crear(datos)
        
        if error:
            flash(error, 'danger')
        else:
            flash(f'Cliente {cliente.nombre} creado correctamente', 'success')
            return redirect(url_for('clientes.detalle', cliente_id=cliente.id))
    
    return render_template('clientes/crear.html', form=form)


@bp.route('/<int:cliente_id>')
def detalle(cliente_id):
    """Ver detalle de cliente"""
    cliente = ClienteService.obtener_por_id(cliente_id)
    historial = ClienteService.obtener_historial_documentos(cliente_id)
    
    return render_template('clientes/detalle.html', 
                          cliente=cliente, 
                          historial=historial)


@bp.route('/<int:cliente_id>/editar', methods=['GET', 'POST'])
def editar(cliente_id):
    """Editar cliente"""
    cliente = ClienteService.obtener_por_id(cliente_id)
    form = ClienteForm(obj=cliente)
    
    if form.validate_on_submit():
        datos = {
            'nombre': form.nombre.data,
            'cif_nif': form.cif_nif.data,
            'direccion': form.direccion.data,
            'codigo_postal': form.codigo_postal.data,
            'ciudad': form.ciudad.data,
            'pais': form.pais.data,
            'telefono': form.telefono.data,
            'email': form.email.data,
            'activo': form.activo.data,
            'notas': form.notas.data
        }
        
        cliente, error = ClienteService.actualizar(cliente_id, datos)
        
        if error:
            flash(error, 'danger')
        else:
            flash(f'Cliente {cliente.nombre} actualizado correctamente', 'success')
            return redirect(url_for('clientes.detalle', cliente_id=cliente.id))
    
    return render_template('clientes/editar.html', form=form, cliente=cliente)


@bp.route('/<int:cliente_id>/eliminar', methods=['POST'])
def eliminar(cliente_id):
    """Eliminar cliente"""
    exito, error = ClienteService.eliminar(cliente_id)
    
    if error:
        flash(error, 'danger')
    else:
        flash('Cliente eliminado correctamente', 'success')
    
    return redirect(url_for('clientes.lista'))


@bp.route('/api/buscar')
def api_buscar():
    """API para autocompletado de clientes"""
    termino = request.args.get('q', '')
    clientes = ClienteService.buscar(termino)
    
    return jsonify([cliente.to_dict() for cliente in clientes])
```

---

## 11. EJEMPLO: app/templates/base.html

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <title>{% block title %}ERP Genérico{% endblock %}</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    
    <!-- CSS -->
    <link rel="stylesheet" href="{{ url_for('static', filename='css/bootstrap.min.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/font-awesome.min.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/smartadmin-production-plugins.min.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/smartadmin-production.min.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/smartadmin-skins.min.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='custom/css/erp_custom.css') }}">
    
    {% block extra_css %}{% endblock %}
</head>
<body class="smart-style-3">
    <!-- HEADER -->
    <header id="header">
        <div id="logo-group">
            <span id="logo">
                <img src="{{ url_for('static', filename='img/logo.png') }}" alt="ERP">
            </span>
        </div>
        
        <div class="pull-right">
            <div id="hide-menu" class="btn-header pull-right">
                <span> <a href="javascript:void(0);" data-action="toggleMenu" title="Collapse Menu"><i class="fa fa-reorder"></i></a> </span>
            </div>
        </div>
    </header>
    
    <!-- LEFT PANEL : NAVIGATION -->
    <aside id="left-panel">
        <nav>
            <ul>
                <li>
                    <a href="{{ url_for('main.dashboard') }}" title="Dashboard">
                        <i class="fa fa-lg fa-fw fa-home"></i> 
                        <span class="menu-item-parent">Dashboard</span>
                    </a>
                </li>
                
                <li>
                    <a href="#"><i class="fa fa-lg fa-fw fa-users"></i> <span class="menu-item-parent">Clientes</span></a>
                    <ul>
                        <li><a href="{{ url_for('clientes.lista') }}">Lista de Clientes</a></li>
                        <li><a href="{{ url_for('clientes.crear') }}">Nuevo Cliente</a></li>
                    </ul>
                </li>
                
                <li>
                    <a href="#"><i class="fa fa-lg fa-fw fa-truck"></i> <span class="menu-item-parent">Proveedores</span></a>
                    <ul>
                        <li><a href="{{ url_for('proveedores.lista') }}">Lista de Proveedores</a></li>
                        <li><a href="{{ url_for('proveedores.crear') }}">Nuevo Proveedor</a></li>
                    </ul>
                </li>
                
                <li>
                    <a href="#"><i class="fa fa-lg fa-fw fa-cubes"></i> <span class="menu-item-parent">Productos</span></a>
                    <ul>
                        <li><a href="{{ url_for('productos.lista') }}">Lista de Productos</a></li>
                        <li><a href="{{ url_for('productos.crear') }}">Nuevo Producto</a></li>
                        <li><a href="{{ url_for('productos.stock') }}">Gestión de Stock</a></li>
                    </ul>
                </li>
                
                <li>
                    <a href="#"><i class="fa fa-lg fa-fw fa-file-text-o"></i> <span class="menu-item-parent">Ventas</span></a>
                    <ul>
                        <li><a href="{{ url_for('ofertas.lista') }}">Ofertas</a></li>
                        <li><a href="{{ url_for('pedidos.lista_venta') }}">Pedidos</a></li>
                        <li><a href="{{ url_for('albaranes.lista') }}">Albaranes</a></li>
                        <li><a href="{{ url_for('facturas.lista') }}">Facturas</a></li>
                    </ul>
                </li>
                
                <li>
                    <a href="#"><i class="fa fa-lg fa-fw fa-shopping-cart"></i> <span class="menu-item-parent">Compras</span></a>
                    <ul>
                        <li><a href="{{ url_for('pedidos.lista_compra') }}">Pedidos de Compra</a></li>
                    </ul>
                </li>
            </ul>
        </nav>
    </aside>
    
    <!-- MAIN PANEL -->
    <div id="main" role="main">
        <!-- RIBBON -->
        <div id="ribbon">
            <ol class="breadcrumb">
                {% block breadcrumb %}
                <li><a href="{{ url_for('main.dashboard') }}">Inicio</a></li>
                {% endblock %}
            </ol>
        </div>
        
        <!-- MAIN CONTENT -->
        <div id="content">
            <!-- Mensajes Flash -->
            {% with messages = get_flashed_messages(with_categories=true) %}
                {% if messages %}
                    {% for category, message in messages %}
                    <div class="alert alert-{{ category }} alert-dismissible">
                        <button type="button" class="close" data-dismiss="alert">&times;</button>
                        {{ message }}
                    </div>
                    {% endfor %}
                {% endif %}
            {% endwith %}
            
            {% block content %}{% endblock %}
        </div>
    </div>
    
    <!-- SCRIPTS -->
    <script src="{{ url_for('static', filename='js/libs/jquery-3.2.1.min.js') }}"></script>
    <script src="{{ url_for('static', filename='js/bootstrap/bootstrap.min.js') }}"></script>
    <script src="{{ url_for('static', filename='js/app.min.js') }}"></script>
    
    {% block extra_js %}{% endblock %}
</body>
</html>
```

---

## 12. EJEMPLO: app/templates/clientes/lista.html

```html
{% extends 'base.html' %}

{% block title %}Clientes - ERP{% endblock %}

{% block breadcrumb %}
{{ super() }}
<li>Clientes</li>
{% endblock %}

{% block content %}
<div class="row">
    <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
        <div class="jarviswidget" id="wid-id-0">
            <header>
                <span class="widget-icon"> <i class="fa fa-users"></i> </span>
                <h2>Lista de Clientes</h2>
                
                <div class="widget-toolbar">
                    <a href="{{ url_for('clientes.crear') }}" class="btn btn-primary btn-sm">
                        <i class="fa fa-plus"></i> Nuevo Cliente
                    </a>
                </div>
            </header>
            
            <div>
                <div class="jarviswidget-editbox"></div>
                <div class="widget-body">
                    <!-- Búsqueda -->
                    <div class="row">
                        <div class="col-sm-6">
                            <form method="get" action="{{ url_for('clientes.lista') }}" class="form-inline">
                                <div class="form-group">
                                    <input type="text" name="q" class="form-control" 
                                           placeholder="Buscar..." value="{{ busqueda }}">
                                    <button type="submit" class="btn btn-default">
                                        <i class="fa fa-search"></i>
                                    </button>
                                </div>
                            </form>
                        </div>
                    </div>
                    
                    <br>
                    
                    <!-- Tabla -->
                    <table class="table table-striped table-hover" id="tabla-clientes">
                        <thead>
                            <tr>
                                <th>Nombre</th>
                                <th>CIF/NIF</th>
                                <th>Ciudad</th>
                                <th>Teléfono</th>
                                <th>Email</th>
                                <th>Estado</th>
                                <th class="text-center">Acciones</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for cliente in clientes %}
                            <tr>
                                <td>{{ cliente.nombre }}</td>
                                <td>{{ cliente.cif_nif }}</td>
                                <td>{{ cliente.ciudad or '-' }}</td>
                                <td>{{ cliente.telefono or '-' }}</td>
                                <td>{{ cliente.email }}</td>
                                <td>
                                    {% if cliente.activo %}
                                        <span class="label label-success">Activo</span>
                                    {% else %}
                                        <span class="label label-default">Inactivo</span>
                                    {% endif %}
                                </td>
                                <td class="text-center">
                                    <a href="{{ url_for('clientes.detalle', cliente_id=cliente.id) }}" 
                                       class="btn btn-xs btn-info" title="Ver">
                                        <i class="fa fa-eye"></i>
                                    </a>
                                    <a href="{{ url_for('clientes.editar', cliente_id=cliente.id) }}" 
                                       class="btn btn-xs btn-warning" title="Editar">
                                        <i class="fa fa-edit"></i>
                                    </a>
                                    <button class="btn btn-xs btn-danger btn-eliminar" 
                                            data-id="{{ cliente.id }}" 
                                            data-nombre="{{ cliente.nombre }}" 
                                            title="Eliminar">
                                        <i class="fa fa-trash"></i>
                                    </button>
                                </td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                    
                    <!-- Paginación -->
                    {% if pagination %}
                    <div class="text-center">
                        <ul class="pagination">
                            <li {% if not pagination.has_prev %}class="disabled"{% endif %}>
                                <a href="{{ url_for('clientes.lista', page=pagination.prev_num) if pagination.has_prev else '#' }}">
                                    &laquo;
                                </a>
                            </li>
                            {% for page_num in pagination.iter_pages() %}
                                {% if page_num %}
                                <li {% if page_num == pagination.page %}class="active"{% endif %}>
                                    <a href="{{ url_for('clientes.lista', page=page_num) }}">{{ page_num }}</a>
                                </li>
                                {% endif %}
                            {% endfor %}
                            <li {% if not pagination.has_next %}class="disabled"{% endif %}>
                                <a href="{{ url_for('clientes.lista', page=pagination.next_num) if pagination.has_next else '#' }}">
                                    &raquo;
                                </a>
                            </li>
                        </ul>
                    </div>
                    {% endif %}
                </div>
            </div>
        </div>
    </div>
</div>

<!-- Modal de confirmación de eliminación -->
<div class="modal fade" id="modalEliminar" tabindex="-1">
    <div class="modal-dialog">
        <div class="modal-content">
            <div class="modal-header">
                <button type="button" class="close" data-dismiss="modal">&times;</button>
                <h4 class="modal-title">Confirmar Eliminación</h4>
            </div>
            <div class="modal-body">
                <p>¿Está seguro que desea eliminar el cliente <strong id="nombreCliente"></strong>?</p>
            </div>
            <div class="modal-footer">
                <form method="post" id="formEliminar">
                    <button type="button" class="btn btn-default" data-dismiss="modal">Cancelar</button>
                    <button type="submit" class="btn btn-danger">Eliminar</button>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}

{% block extra_js %}
<script>
$(document).ready(function() {
    // Eliminar cliente
    $('.btn-eliminar').click(function() {
        var clienteId = $(this).data('id');
        var nombre = $(this).data('nombre');
        
        $('#nombreCliente').text(nombre);
        $('#formEliminar').attr('action', '/clientes/' + clienteId + '/eliminar');
        $('#modalEliminar').modal('show');
    });
    
    // DataTable
    $('#tabla-clientes').DataTable({
        "language": {
            "url": "//cdn.datatables.net/plug-ins/1.10.24/i18n/Spanish.json"
        }
    });
});
</script>
{% endblock %}
```

---

## 13. EJEMPLO: app/utils/validators.py

```python
import re
from wtforms.validators import ValidationError


def validar_cif_nif(valor):
    """
    Valida formato básico de CIF/NIF español
    Esta es una validación simple, se puede mejorar con algoritmos más complejos
    """
    if not valor:
        return False
    
    # Eliminar espacios y guiones
    valor = valor.upper().replace(' ', '').replace('-', '')
    
    # CIF: Letra + 8 números
    # NIF: 8 números + Letra
    # NIE: X/Y/Z + 7 números + Letra
    
    patron_nif = r'^\d{8}[A-Z]$'
    patron_cif = r'^[A-Z]\d{7}[A-Z0-9]$'
    patron_nie = r'^[XYZ]\d{7}[A-Z]$'
    
    return bool(re.match(patron_nif, valor) or 
                re.match(patron_cif, valor) or 
                re.match(patron_nie, valor))


class CifNifValidator:
    """Validador de CIF/NIF para WTForms"""
    
    def __init__(self, message=None):
        if not message:
            message = 'CIF/NIF inválido'
        self.message = message
    
    def __call__(self, form, field):
        if not validar_cif_nif(field.data):
            raise ValidationError(self.message)
```

---

## 14. EJEMPLO: app/utils/helpers.py

```python
from datetime import datetime


def format_currency(valor):
    """Formatea un número como moneda"""
    try:
        return f"{float(valor):,.2f} €".replace(',', 'X').replace('.', ',').replace('X', '.')
    except (ValueError, TypeError):
        return "0,00 €"


def format_date(fecha, formato='%d/%m/%Y'):
    """Formatea una fecha"""
    if isinstance(fecha, str):
        try:
            fecha = datetime.strptime(fecha, '%Y-%m-%d')
        except ValueError:
            return fecha
    
    if isinstance(fecha, datetime):
        return fecha.strftime(formato)
    
    return fecha


def generar_numero_documento(prefijo, modelo, campo_numero='numero'):
    """Genera un número único para un documento"""
    from app import db
    
    ultimo = db.session.query(db.func.max(getattr(modelo, campo_numero))).scalar()
    
    if ultimo:
        # Extraer el número del formato PREFIJO-0001
        try:
            numero = int(ultimo.split('-')[1]) + 1
        except (IndexError, ValueError):
            numero = 1
    else:
        numero = 1
    
    return f"{prefijo}-{numero:04d}"
```

---

## 15. COMANDOS ÚTILES

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual (Windows)
venv\Scripts\activate

# Activar entorno virtual (Linux/Mac)
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Inicializar base de datos
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# O ejecutar el script SQL directamente
sqlite3 instance/erp.db < create_database.sql

# Ejecutar la aplicación
python run.py

# O con Flask
flask run

# Ejecutar en modo debug
export FLASK_ENV=development  # Linux/Mac
set FLASK_ENV=development  # Windows
flask run --debug
```

---

## CONCLUSIÓN

Estos ejemplos proporcionan una base sólida para comenzar la implementación. Puedes:

1. Copiar la estructura propuesta
2. Adaptar los ejemplos a tus necesidades
3. Seguir el mismo patrón para los demás módulos
4. Consultar la documentación completa en los otros archivos .md

**¡El proyecto está listo para implementarse!** 🚀
