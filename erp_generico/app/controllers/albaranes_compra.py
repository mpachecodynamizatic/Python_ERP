"""
Controlador de Albaranes de Compra
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file
from flask_login import login_required
from app.services.albaran_compra_service import AlbaranCompraService
from app.services.pdf_service import PDFService

albaranes_compra_bp = Blueprint('albaranes_compra', __name__, url_prefix='/albaranes-compra')


@albaranes_compra_bp.route('/')
def lista():
    """Lista de albaranes de compra"""
    page = request.args.get('page', 1, type=int)
    estado = request.args.get('estado', '')
    
    albaranes = AlbaranCompraService.obtener_todas(page=page, per_page=25, estado=estado if estado else None)
    
    return render_template('albaranes_compra/lista.html', albaranes=albaranes, estado_filtro=estado)


@albaranes_compra_bp.route('/<int:albaran_id>')
def detalle(albaran_id):
    """Ver detalle de un albarán de compra"""
    albaran = AlbaranCompraService.obtener_por_id(albaran_id)
    if not albaran:
        flash('Albarán de compra no encontrado', 'danger')
        return redirect(url_for('albaranes_compra.lista'))
    
    return render_template('albaranes_compra/detalle.html', albaran=albaran)


@albaranes_compra_bp.route('/crear_desde_pedido/<int:pedido_id>', methods=['POST'])
def crear_desde_pedido(pedido_id):
    """Crear albarán de compra desde un pedido"""
    try:
        albaran = AlbaranCompraService.crear_desde_pedido(pedido_id)
        flash(f'Albarán de compra {albaran.numero} creado correctamente', 'success')
        return redirect(url_for('albaranes_compra.detalle', albaran_id=albaran.id))
    except Exception as e:
        flash(f'Error al crear el albarán: {str(e)}', 'danger')
        return redirect(url_for('pedidos_compra.detalle', pedido_id=pedido_id))


@albaranes_compra_bp.route('/<int:albaran_id>/cambiar_estado/<estado>', methods=['POST'])
def cambiar_estado(albaran_id, estado):
    """Cambiar el estado de un albarán de compra"""
    try:
        albaran = AlbaranCompraService.cambiar_estado(albaran_id, estado)
        flash(f'Estado del albarán actualizado a: {estado}', 'success')
    except Exception as e:
        flash(f'Error al cambiar el estado: {str(e)}', 'danger')
    
    return redirect(url_for('albaranes_compra.detalle', albaran_id=albaran_id))


@albaranes_compra_bp.route('/<int:albaran_id>/pdf')
@login_required
def generar_pdf(albaran_id):
    """Generar PDF del albarán de compra"""
    albaran = AlbaranCompraService.obtener_por_id(albaran_id)
    if not albaran:
        flash('Albarán de compra no encontrado', 'danger')
        return redirect(url_for('albaranes_compra.lista'))
    
    pdf_buffer = PDFService.generar_albaran_compra(albaran)
    return send_file(
        pdf_buffer,
        mimetype='application/pdf',
        as_attachment=False,
        download_name=f'albaran_compra_{albaran.numero}.pdf'
    )
