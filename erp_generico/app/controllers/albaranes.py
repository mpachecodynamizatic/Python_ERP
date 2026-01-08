"""
Controlador de Albaranes
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, send_file
from flask_login import login_required
from app import db
from app.models.albaran import Albaran
from app.models.pedido import Pedido
from app.models.cliente import Cliente
from app.models.producto import Producto
from app.services.albaran_service import AlbaranService
from app.services.pdf_service import PDFService
from app.forms.documento_form import AlbaranForm

albaranes_bp = Blueprint('albaranes', __name__, url_prefix='/albaranes')


@albaranes_bp.route('/')
def lista():
    """Lista de albaranes"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    estado = request.args.get('estado', '')
    
    if search:
        albaranes = AlbaranService.buscar(search, page=page, per_page=25)
    else:
        albaranes = AlbaranService.obtener_todos(page=page, per_page=25, estado=estado if estado else None)
    
    return render_template('albaranes/lista.html', albaranes=albaranes, search=search, estado_filtro=estado)


@albaranes_bp.route('/crear', methods=['GET', 'POST'])
def crear():
    """Crear nuevo albarán"""
    form = AlbaranForm()
    
    form.cliente_id.choices = [(0, 'Seleccione un cliente...')] + [
        (c.id, c.nombre) for c in Cliente.query.filter_by(activo=True).order_by(Cliente.nombre).all()
    ]
    form.pedido_id.choices = [(0, 'Sin pedido origen')] + [
        (p.id, f'{p.numero} - {p.cliente.nombre}') for p in Pedido.query.filter(Pedido.estado.in_(['pendiente', 'en_preparacion', 'enviado'])).order_by(Pedido.fecha.desc()).all()
    ]
    
    if form.validate_on_submit():
        try:
            import json
            lineas_json = request.form.get('lineas_json', '[]')
            lineas_datos = json.loads(lineas_json)
            
            if not lineas_datos:
                flash('Debe agregar al menos una línea al albarán', 'danger')
                return render_template('albaranes/crear.html', form=form, productos=Producto.query.filter_by(activo=True).all())
            
            datos_albaran = {
                'cliente_id': form.cliente_id.data,
                'pedido_id': form.pedido_id.data if form.pedido_id.data > 0 else None,
                'fecha': form.fecha.data,
                'fecha_entrega': form.fecha_entrega.data,
                'estado': form.estado.data,
                'direccion_entrega': form.direccion_entrega.data,
                'codigo_postal_entrega': form.codigo_postal_entrega.data,
                'ciudad_entrega': form.ciudad_entrega.data,
                'descuento_porcentaje': form.descuento_porcentaje.data or 0,
                'iva_porcentaje': form.iva_porcentaje.data,
                'observaciones': form.observaciones.data
            }
            
            albaran = AlbaranService.crear(datos_albaran, lineas_datos)
            flash(f'Albarán {albaran.numero} creado correctamente', 'success')
            return redirect(url_for('albaranes.detalle', albaran_id=albaran.id))
            
        except Exception as e:
            flash(f'Error al crear el albarán: {str(e)}', 'danger')
    
    productos = Producto.query.filter_by(activo=True).order_by(Producto.nombre).all()
    return render_template('albaranes/crear.html', form=form, productos=productos)


@albaranes_bp.route('/crear_desde_pedido/<int:pedido_id>', methods=['GET', 'POST'])
def crear_desde_pedido(pedido_id):
    """Crear albarán desde pedido"""
    try:
        albaran = AlbaranService.crear_desde_pedido(pedido_id)
        flash(f'Albarán {albaran.numero} creado desde pedido correctamente', 'success')
        return redirect(url_for('albaranes.detalle', albaran_id=albaran.id))
    except Exception as e:
        flash(f'Error al crear el albarán: {str(e)}', 'danger')
        return redirect(url_for('pedidos.detalle', pedido_id=pedido_id))


@albaranes_bp.route('/<int:albaran_id>')
def detalle(albaran_id):
    """Detalle de albarán"""
    albaran = AlbaranService.obtener_por_id(albaran_id)
    if not albaran:
        flash('Albarán no encontrado', 'danger')
        return redirect(url_for('albaranes.lista'))
    
    return render_template('albaranes/detalle.html', albaran=albaran)


@albaranes_bp.route('/<int:albaran_id>/editar', methods=['GET', 'POST'])
def editar(albaran_id):
    """Editar albarán"""
    albaran = AlbaranService.obtener_por_id(albaran_id)
    if not albaran:
        flash('Albarán no encontrado', 'danger')
        return redirect(url_for('albaranes.lista'))
    
    form = AlbaranForm(obj=albaran)
    form.cliente_id.choices = [(0, 'Seleccione un cliente...')] + [
        (c.id, c.nombre) for c in Cliente.query.filter_by(activo=True).order_by(Cliente.nombre).all()
    ]
    form.pedido_id.choices = [(0, 'Sin pedido origen')] + [
        (p.id, f'{p.numero} - {p.cliente.nombre}') for p in Pedido.query.filter(Pedido.estado.in_(['pendiente', 'en_preparacion', 'enviado'])).order_by(Pedido.fecha.desc()).all()
    ]
    
    if form.validate_on_submit():
        try:
            import json
            lineas_json = request.form.get('lineas_json', '[]')
            lineas_datos = json.loads(lineas_json)
            
            if not lineas_datos:
                flash('Debe agregar al menos una línea al albarán', 'danger')
                return render_template('albaranes/editar.html', form=form, albaran=albaran, productos=Producto.query.filter_by(activo=True).all())
            
            datos_albaran = {
                'cliente_id': form.cliente_id.data,
                'pedido_id': form.pedido_id.data if form.pedido_id.data > 0 else None,
                'fecha': form.fecha.data,
                'fecha_entrega': form.fecha_entrega.data,
                'estado': form.estado.data,
                'direccion_entrega': form.direccion_entrega.data,
                'codigo_postal_entrega': form.codigo_postal_entrega.data,
                'ciudad_entrega': form.ciudad_entrega.data,
                'descuento_porcentaje': form.descuento_porcentaje.data or 0,
                'iva_porcentaje': form.iva_porcentaje.data,
                'observaciones': form.observaciones.data
            }
            
            albaran = AlbaranService.actualizar(albaran_id, datos_albaran, lineas_datos)
            flash(f'Albarán {albaran.numero} actualizado correctamente', 'success')
            return redirect(url_for('albaranes.detalle', albaran_id=albaran.id))
            
        except Exception as e:
            flash(f'Error al actualizar el albarán: {str(e)}', 'danger')
    
    productos = Producto.query.filter_by(activo=True).order_by(Producto.nombre).all()
    return render_template('albaranes/editar.html', form=form, albaran=albaran, productos=productos)


@albaranes_bp.route('/<int:albaran_id>/eliminar', methods=['POST'])
def eliminar(albaran_id):
    """Eliminar albarán"""
    try:
        AlbaranService.eliminar(albaran_id)
        flash('Albarán eliminado correctamente', 'success')
    except Exception as e:
        flash(f'Error al eliminar el albarán: {str(e)}', 'danger')
    
    return redirect(url_for('albaranes.lista'))


@albaranes_bp.route('/<int:albaran_id>/cambiar_estado/<estado>', methods=['POST'])
def cambiar_estado(albaran_id, estado):
    """Cambiar estado de albarán"""
    try:
        albaran = AlbaranService.cambiar_estado(albaran_id, estado)
        flash(f'Estado cambiado a {albaran.estado}', 'success')
    except Exception as e:
        flash(f'Error al cambiar el estado: {str(e)}', 'danger')
    
    return redirect(url_for('albaranes.detalle', albaran_id=albaran_id))


@albaranes_bp.route('/api/buscar')
def api_buscar():
    """API para buscar albaranes"""
    termino = request.args.get('q', '')
    if len(termino) < 2:
        return jsonify([])
    
    albaranes = Albaran.query.filter(Albaran.numero.ilike(f'%{termino}%')).limit(10).all()
    return jsonify([{'id': a.id, 'numero': a.numero, 'cliente': a.cliente.nombre} for a in albaranes])


@albaranes_bp.route('/<int:albaran_id>/pdf')
@login_required
def generar_pdf(albaran_id):
    """Generar PDF del albarán"""
    try:
        albaran = Albaran.query.get_or_404(albaran_id)
        pdf_buffer = PDFService.generar_albaran(albaran)
        
        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=False,
            download_name=f'Albaran_{albaran.numero}.pdf'
        )
    except Exception as e:
        flash(f'Error al generar el PDF: {str(e)}', 'danger')
        return redirect(url_for('albaranes.detalle', albaran_id=albaran_id))
