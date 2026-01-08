from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.services.proveedor_service import ProveedorService
from app.forms.proveedor_form import ProveedorForm

bp = Blueprint('proveedores', __name__, url_prefix='/proveedores')


@bp.route('/')
def lista():
    """Lista de proveedores"""
    page = request.args.get('page', 1, type=int)
    busqueda = request.args.get('q', '')
    
    if busqueda:
        proveedores = ProveedorService.buscar(busqueda)
        pagination = None
    else:
        pagination = ProveedorService.obtener_todos(page=page)
        proveedores = pagination.items if pagination else []
    
    return render_template('proveedores/lista.html', 
                          proveedores=proveedores, 
                          pagination=pagination,
                          busqueda=busqueda)


@bp.route('/crear', methods=['GET', 'POST'])
def crear():
    """Crear nuevo proveedor"""
    form = ProveedorForm()
    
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
        
        proveedor, error = ProveedorService.crear(datos)
        
        if error:
            flash(error, 'danger')
        else:
            flash(f'Proveedor {proveedor.nombre} creado correctamente', 'success')
            return redirect(url_for('proveedores.detalle', proveedor_id=proveedor.id))
    
    return render_template('proveedores/crear.html', form=form)


@bp.route('/<int:proveedor_id>')
def detalle(proveedor_id):
    """Ver detalle de proveedor"""
    proveedor = ProveedorService.obtener_por_id(proveedor_id)
    return render_template('proveedores/detalle.html', proveedor=proveedor)


@bp.route('/<int:proveedor_id>/editar', methods=['GET', 'POST'])
def editar(proveedor_id):
    """Editar proveedor"""
    proveedor = ProveedorService.obtener_por_id(proveedor_id)
    form = ProveedorForm(obj=proveedor)
    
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
        
        proveedor, error = ProveedorService.actualizar(proveedor_id, datos)
        
        if error:
            flash(error, 'danger')
        else:
            flash(f'Proveedor {proveedor.nombre} actualizado correctamente', 'success')
            return redirect(url_for('proveedores.detalle', proveedor_id=proveedor.id))
    
    return render_template('proveedores/editar.html', form=form, proveedor=proveedor)


@bp.route('/<int:proveedor_id>/eliminar', methods=['POST'])
def eliminar(proveedor_id):
    """Eliminar proveedor"""
    exito, error = ProveedorService.eliminar(proveedor_id)
    
    if error:
        flash(error, 'danger')
    else:
        flash('Proveedor eliminado correctamente', 'success')
    
    return redirect(url_for('proveedores.lista'))


@bp.route('/api/buscar')
def api_buscar():
    """API para autocompletado de proveedores"""
    termino = request.args.get('q', '')
    proveedores = ProveedorService.buscar(termino)
    
    return jsonify([proveedor.to_dict() for proveedor in proveedores])
