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
        clientes = pagination.items if pagination else []
    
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
    return render_template('clientes/detalle.html', cliente=cliente)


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
