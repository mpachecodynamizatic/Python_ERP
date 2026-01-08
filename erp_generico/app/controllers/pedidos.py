"""
Controlador de Pedidos
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, send_file
from flask_login import login_required
from app import db
from app.models.pedido import Pedido
from app.models.oferta import Oferta
from app.models.cliente import Cliente
from app.models.producto import Producto
from app.services.pedido_service import PedidoService
from app.services.albaran_service import AlbaranService
from app.services.pdf_service import PDFService
from app.forms.documento_form import PedidoForm

pedidos_bp = Blueprint('pedidos', __name__, url_prefix='/pedidos')


@pedidos_bp.route('/')
def lista():
    """Lista de pedidos"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    estado = request.args.get('estado', '')
    
    if search:
        pedidos = PedidoService.buscar(search, page=page, per_page=25)
    else:
        pedidos = PedidoService.obtener_todos(page=page, per_page=25, estado=estado if estado else None)
    
    return render_template('pedidos/lista.html', pedidos=pedidos, search=search, estado_filtro=estado)


@pedidos_bp.route('/crear', methods=['GET', 'POST'])
def crear():
    """Crear nuevo pedido"""
    form = PedidoForm()
    
    # Cargar clientes y ofertas
    form.cliente_id.choices = [(0, 'Seleccione un cliente...')] + [
        (c.id, c.nombre) for c in Cliente.query.filter_by(activo=True).order_by(Cliente.nombre).all()
    ]
    form.oferta_id.choices = [(0, 'Sin oferta origen')] + [
        (o.id, f'{o.numero} - {o.cliente.nombre}') for o in Oferta.query.filter_by(estado='aceptada').order_by(Oferta.fecha.desc()).all()
    ]
    
    if form.validate_on_submit():
        try:
            import json
            lineas_json = request.form.get('lineas_json', '[]')
            lineas_datos = json.loads(lineas_json)
            
            if not lineas_datos:
                flash('Debe agregar al menos una línea al pedido', 'danger')
                return render_template('pedidos/crear.html', form=form, productos=Producto.query.filter_by(activo=True).all())
            
            datos_pedido = {
                'cliente_id': form.cliente_id.data,
                'oferta_id': form.oferta_id.data if form.oferta_id.data > 0 else None,
                'fecha': form.fecha.data,
                'fecha_entrega_prevista': form.fecha_entrega_prevista.data,
                'estado': form.estado.data,
                'direccion_entrega': form.direccion_entrega.data,
                'codigo_postal_entrega': form.codigo_postal_entrega.data,
                'ciudad_entrega': form.ciudad_entrega.data,
                'descuento_porcentaje': form.descuento_porcentaje.data or 0,
                'iva_porcentaje': form.iva_porcentaje.data,
                'observaciones': form.observaciones.data
            }
            
            pedido = PedidoService.crear(datos_pedido, lineas_datos)
            flash(f'Pedido {pedido.numero} creado correctamente', 'success')
            return redirect(url_for('pedidos.detalle', pedido_id=pedido.id))
            
        except Exception as e:
            flash(f'Error al crear el pedido: {str(e)}', 'danger')
    
    productos = Producto.query.filter_by(activo=True).order_by(Producto.nombre).all()
    return render_template('pedidos/crear.html', form=form, productos=productos)


@pedidos_bp.route('/crear_desde_oferta/<int:oferta_id>', methods=['POST'])
def crear_desde_oferta(oferta_id):
    """Crear pedido desde oferta y eliminar la oferta"""
    try:
        pedido = PedidoService.crear_desde_oferta(oferta_id)
        flash(f'Pedido {pedido.numero} creado correctamente. La oferta ha sido eliminada.', 'success')
        return redirect(url_for('pedidos.detalle', pedido_id=pedido.id))
    except Exception as e:
        flash(f'Error al crear el pedido: {str(e)}', 'danger')
        return redirect(url_for('ofertas.detalle', oferta_id=oferta_id))


@pedidos_bp.route('/<int:pedido_id>')
def detalle(pedido_id):
    """Detalle de pedido"""
    pedido = PedidoService.obtener_por_id(pedido_id)
    if not pedido:
        flash('Pedido no encontrado', 'danger')
        return redirect(url_for('pedidos.lista'))
    
    return render_template('pedidos/detalle.html', pedido=pedido)


@pedidos_bp.route('/<int:pedido_id>/editar', methods=['GET', 'POST'])
def editar(pedido_id):
    """Editar pedido"""
    pedido = PedidoService.obtener_por_id(pedido_id)
    if not pedido:
        flash('Pedido no encontrado', 'danger')
        return redirect(url_for('pedidos.lista'))
    
    form = PedidoForm(obj=pedido)
    form.cliente_id.choices = [(0, 'Seleccione un cliente...')] + [
        (c.id, c.nombre) for c in Cliente.query.filter_by(activo=True).order_by(Cliente.nombre).all()
    ]
    form.oferta_id.choices = [(0, 'Sin oferta origen')] + [
        (o.id, f'{o.numero} - {o.cliente.nombre}') for o in Oferta.query.filter_by(estado='aceptada').order_by(Oferta.fecha.desc()).all()
    ]
    
    if form.validate_on_submit():
        try:
            import json
            lineas_json = request.form.get('lineas_json', '[]')
            lineas_datos = json.loads(lineas_json)
            
            if not lineas_datos:
                flash('Debe agregar al menos una línea al pedido', 'danger')
                return render_template('pedidos/editar.html', form=form, pedido=pedido, productos=Producto.query.filter_by(activo=True).all())
            
            datos_pedido = {
                'cliente_id': form.cliente_id.data,
                'oferta_id': form.oferta_id.data if form.oferta_id.data > 0 else None,
                'fecha': form.fecha.data,
                'fecha_entrega_prevista': form.fecha_entrega_prevista.data,
                'estado': form.estado.data,
                'direccion_entrega': form.direccion_entrega.data,
                'codigo_postal_entrega': form.codigo_postal_entrega.data,
                'ciudad_entrega': form.ciudad_entrega.data,
                'descuento_porcentaje': form.descuento_porcentaje.data or 0,
                'iva_porcentaje': form.iva_porcentaje.data,
                'observaciones': form.observaciones.data
            }
            
            pedido = PedidoService.actualizar(pedido_id, datos_pedido, lineas_datos)
            flash(f'Pedido {pedido.numero} actualizado correctamente', 'success')
            return redirect(url_for('pedidos.detalle', pedido_id=pedido.id))
            
        except Exception as e:
            flash(f'Error al actualizar el pedido: {str(e)}', 'danger')
    
    productos = Producto.query.filter_by(activo=True).order_by(Producto.nombre).all()
    return render_template('pedidos/editar.html', form=form, pedido=pedido, productos=productos)


@pedidos_bp.route('/<int:pedido_id>/eliminar', methods=['POST'])
def eliminar(pedido_id):
    """Eliminar pedido"""
    try:
        PedidoService.eliminar(pedido_id)
        flash('Pedido eliminado correctamente', 'success')
    except Exception as e:
        flash(f'Error al eliminar el pedido: {str(e)}', 'danger')
    
    return redirect(url_for('pedidos.lista'))


@pedidos_bp.route('/<int:pedido_id>/cambiar_estado/<estado>', methods=['POST'])
def cambiar_estado(pedido_id, estado):
    """Cambiar estado de pedido"""
    try:
        pedido = PedidoService.cambiar_estado(pedido_id, estado)
        flash(f'Estado cambiado a {pedido.estado}', 'success')
        
        # Si se marca como enviado, generar albarán automáticamente
        if estado == 'enviado':
            try:
                albaran = AlbaranService.crear_desde_pedido(pedido_id)
                flash(f'Albarán {albaran.numero} generado automáticamente', 'info')
            except Exception as e:
                flash(f'Advertencia: No se pudo generar el albarán automáticamente: {str(e)}', 'warning')
    except Exception as e:
        flash(f'Error al cambiar el estado: {str(e)}', 'danger')
    
    return redirect(url_for('pedidos.detalle', pedido_id=pedido_id))


@pedidos_bp.route('/api/buscar')
def api_buscar():
    """API para buscar pedidos"""
    termino = request.args.get('q', '')
    if len(termino) < 2:
        return jsonify([])
    
    pedidos = Pedido.query.filter(Pedido.numero.ilike(f'%{termino}%')).limit(10).all()
    return jsonify([{'id': p.id, 'numero': p.numero, 'cliente': p.cliente.nombre} for p in pedidos])


@pedidos_bp.route('/<int:pedido_id>/pdf')
@login_required
def generar_pdf(pedido_id):
    """Generar PDF del pedido"""
    try:
        pedido = Pedido.query.get_or_404(pedido_id)
        pdf_buffer = PDFService.generar_pedido(pedido)
        
        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=False,
            download_name=f'Pedido_{pedido.numero}.pdf'
        )
    except Exception as e:
        flash(f'Error al generar el PDF: {str(e)}', 'danger')
        return redirect(url_for('pedidos.detalle', pedido_id=pedido_id))
