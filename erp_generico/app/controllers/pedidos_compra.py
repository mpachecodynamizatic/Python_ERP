"""
Controlador de Pedidos de Compra
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file
from flask_login import login_required
from datetime import datetime
from app import db
from app.models.pedido_compra import PedidoCompra
from app.models.proveedor import Proveedor
from app.models.producto import Producto
from app.services.pedido_compra_service import PedidoCompraService
from app.services.albaran_compra_service import AlbaranCompraService
from app.services.pdf_service import PDFService

pedidos_compra_bp = Blueprint('pedidos_compra', __name__, url_prefix='/pedidos-compra')


@pedidos_compra_bp.route('/')
def lista():
    """Lista de pedidos de compra"""
    page = request.args.get('page', 1, type=int)
    estado = request.args.get('estado', '')
    
    pedidos = PedidoCompraService.obtener_todas(page=page, per_page=25, estado=estado if estado else None)
    
    return render_template('pedidos_compra/lista.html', pedidos=pedidos, estado_filtro=estado)


@pedidos_compra_bp.route('/crear', methods=['GET', 'POST'])
def crear():
    """Crear nuevo pedido de compra"""
    if request.method == 'GET':
        proveedores = Proveedor.query.filter_by(activo=True).order_by(Proveedor.nombre).all()
        productos = Producto.query.filter_by(activo=True).order_by(Producto.nombre).all()
        productos_json = [{
            'id': p.id,
            'codigo': p.codigo,
            'nombre': p.nombre,
            'precio_compra': float(p.precio) * 0.6  # Precio de compra estimado (60% del precio de venta)
        } for p in productos]
        return render_template('pedidos_compra/crear.html', proveedores=proveedores, productos=productos_json)
    
    # POST: Procesar formulario
    try:
        lineas_json = request.form.get('lineas_json', '[]')
        import json
        lineas_datos = json.loads(lineas_json)
        
        if not lineas_datos:
            flash('Debe agregar al menos una línea al pedido', 'danger')
            return redirect(url_for('pedidos_compra.crear'))
        
        datos_pedido = {
            'proveedor_id': int(request.form['proveedor_id']),
            'fecha': datetime.strptime(request.form['fecha'], '%Y-%m-%d').date(),
            'fecha_entrega_prevista': datetime.strptime(request.form['fecha_entrega_prevista'], '%Y-%m-%d').date() if request.form.get('fecha_entrega_prevista') else None,
            'observaciones': request.form.get('observaciones')
        }
        
        pedido = PedidoCompraService.crear(datos_pedido, lineas_datos)
        
        flash(f'Pedido de compra {pedido.numero} creado correctamente', 'success')
        return redirect(url_for('pedidos_compra.detalle', pedido_id=pedido.id))
        
    except Exception as e:
        flash(f'Error al crear el pedido de compra: {str(e)}', 'danger')
        return redirect(url_for('pedidos_compra.crear'))


@pedidos_compra_bp.route('/<int:pedido_id>')
def detalle(pedido_id):
    """Ver detalle de un pedido de compra"""
    pedido = PedidoCompraService.obtener_por_id(pedido_id)
    if not pedido:
        flash('Pedido de compra no encontrado', 'danger')
        return redirect(url_for('pedidos_compra.lista'))
    
    return render_template('pedidos_compra/detalle.html', pedido=pedido)


@pedidos_compra_bp.route('/<int:pedido_id>/cambiar_estado/<estado>', methods=['POST'])
def cambiar_estado(pedido_id, estado):
    """Cambiar el estado de un pedido de compra"""
    try:
        pedido = PedidoCompraService.cambiar_estado(pedido_id, estado)
        flash(f'Estado del pedido actualizado a: {estado}', 'success')
        
        # Si se marca como recibido, generar albarán automáticamente
        if estado == 'recibido':
            try:
                albaran = AlbaranCompraService.crear_desde_pedido(pedido_id)
                flash(f'Albarán de compra {albaran.numero} generado automáticamente', 'info')
            except Exception as e:
                flash(f'Advertencia: No se pudo generar el albarán automáticamente: {str(e)}', 'warning')
    except Exception as e:
        flash(f'Error al cambiar el estado: {str(e)}', 'danger')
    
    return redirect(url_for('pedidos_compra.detalle', pedido_id=pedido_id))


@pedidos_compra_bp.route('/<int:pedido_id>/pdf')
@login_required
def generar_pdf(pedido_id):
    """Generar PDF del pedido de compra"""
    pedido = PedidoCompraService.obtener_por_id(pedido_id)
    if not pedido:
        flash('Pedido de compra no encontrado', 'danger')
        return redirect(url_for('pedidos_compra.lista'))
    
    pdf_buffer = PDFService.generar_pedido_compra(pedido)
    return send_file(
        pdf_buffer,
        mimetype='application/pdf',
        as_attachment=False,
        download_name=f'pedido_compra_{pedido.numero}.pdf'
    )
