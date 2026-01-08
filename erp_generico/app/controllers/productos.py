from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.services.producto_service import ProductoService
from app.forms.producto_form import ProductoForm

bp = Blueprint('productos', __name__, url_prefix='/productos')


@bp.route('/')
def lista():
    """Lista de productos"""
    page = request.args.get('page', 1, type=int)
    busqueda = request.args.get('q', '')
    
    if busqueda:
        productos = ProductoService.buscar(busqueda)
        pagination = None
    else:
        pagination = ProductoService.obtener_todos(page=page)
        productos = pagination.items if pagination else []
    
    return render_template('productos/lista.html', 
                          productos=productos, 
                          pagination=pagination,
                          busqueda=busqueda)


@bp.route('/crear', methods=['GET', 'POST'])
def crear():
    """Crear nuevo producto"""
    form = ProductoForm()
    
    if form.validate_on_submit():
        datos = {
            'codigo': form.codigo.data,
            'nombre': form.nombre.data,
            'descripcion': form.descripcion.data,
            'tipo': form.tipo.data,
            'precio': form.precio.data,
            'stock_actual': form.stock_actual.data,
            'stock_minimo': form.stock_minimo.data,
            'activo': form.activo.data
        }
        
        producto, error = ProductoService.crear(datos)
        
        if error:
            flash(error, 'danger')
        else:
            flash(f'Producto {producto.nombre} creado correctamente', 'success')
            return redirect(url_for('productos.detalle', producto_id=producto.id))
    
    return render_template('productos/crear.html', form=form)


@bp.route('/<int:producto_id>')
def detalle(producto_id):
    """Ver detalle de producto"""
    producto = ProductoService.obtener_por_id(producto_id)
    return render_template('productos/detalle.html', producto=producto)


@bp.route('/<int:producto_id>/editar', methods=['GET', 'POST'])
def editar(producto_id):
    """Editar producto"""
    producto = ProductoService.obtener_por_id(producto_id)
    form = ProductoForm(obj=producto)
    
    if form.validate_on_submit():
        datos = {
            'codigo': form.codigo.data,
            'nombre': form.nombre.data,
            'descripcion': form.descripcion.data,
            'tipo': form.tipo.data,
            'precio': form.precio.data,
            'stock_actual': form.stock_actual.data,
            'stock_minimo': form.stock_minimo.data,
            'activo': form.activo.data
        }
        
        producto, error = ProductoService.actualizar(producto_id, datos)
        
        if error:
            flash(error, 'danger')
        else:
            flash(f'Producto {producto.nombre} actualizado correctamente', 'success')
            return redirect(url_for('productos.detalle', producto_id=producto.id))
    
    return render_template('productos/editar.html', form=form, producto=producto)


@bp.route('/<int:producto_id>/eliminar', methods=['POST'])
def eliminar(producto_id):
    """Eliminar producto"""
    exito, error = ProductoService.eliminar(producto_id)
    
    if error:
        flash(error, 'danger')
    else:
        flash('Producto eliminado correctamente', 'success')
    
    return redirect(url_for('productos.lista'))


@bp.route('/api/buscar')
def api_buscar():
    """API para autocompletado de productos"""
    termino = request.args.get('q', '')
    productos = ProductoService.buscar(termino)
    
    return jsonify([producto.to_dict() for producto in productos])


@bp.route('/stock')
def stock():
    """Vista de gestión de stock"""
    productos_stock_bajo = ProductoService.obtener_con_stock_bajo()
    return render_template('productos/stock.html', productos_stock_bajo=productos_stock_bajo)
