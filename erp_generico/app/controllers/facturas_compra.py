"""
Controlador de Facturas de Compra
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file
from flask_login import login_required
from app import db
from app.models.factura_compra import FacturaCompra
from app.services.factura_compra_service import FacturaCompraService
from app.services.pdf_service import PDFService

facturas_compra_bp = Blueprint('facturas_compra', __name__, url_prefix='/facturas-compra')


@facturas_compra_bp.route('/')
def lista():
    """Lista de facturas de compra"""
    page = request.args.get('page', 1, type=int)
    estado = request.args.get('estado', '')
    
    facturas = FacturaCompraService.obtener_todas(page=page, per_page=25, estado=estado if estado else None)
    
    return render_template('facturas_compra/lista.html', facturas=facturas, estado_filtro=estado)


@facturas_compra_bp.route('/<int:factura_id>')
def detalle(factura_id):
    """Ver detalle de una factura de compra"""
    factura = FacturaCompraService.obtener_por_id(factura_id)
    if not factura:
        flash('Factura de compra no encontrada', 'danger')
        return redirect(url_for('facturas_compra.lista'))
    
    return render_template('facturas_compra/detalle.html', factura=factura)


@facturas_compra_bp.route('/crear_desde_albaran/<int:albaran_id>', methods=['POST'])
def crear_desde_albaran(albaran_id):
    """Crear factura de compra desde un albarán"""
    try:
        factura = FacturaCompraService.crear_desde_albaran(albaran_id)
        flash(f'Factura de compra {factura.numero} creada correctamente', 'success')
        return redirect(url_for('facturas_compra.detalle', factura_id=factura.id))
    except Exception as e:
        flash(f'Error al crear la factura: {str(e)}', 'danger')
        return redirect(url_for('albaranes_compra.detalle', albaran_id=albaran_id))


@facturas_compra_bp.route('/<int:factura_id>/cambiar_estado/<estado>', methods=['POST'])
def cambiar_estado(factura_id, estado):
    """Cambiar el estado de una factura de compra"""
    try:
        factura = FacturaCompraService.cambiar_estado(factura_id, estado)
        flash(f'Estado de la factura actualizado a: {estado}', 'success')
    except Exception as e:
        flash(f'Error al cambiar el estado: {str(e)}', 'danger')
    
    return redirect(url_for('facturas_compra.detalle', factura_id=factura_id))


@facturas_compra_bp.route('/<int:factura_id>/pdf')
@login_required
def generar_pdf(factura_id):
    """Generar PDF de la factura de compra"""
    try:
        factura = FacturaCompra.query.get_or_404(factura_id)
        pdf_buffer = PDFService.generar_factura_compra(factura)
        
        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=False,
            download_name=f'Factura_Compra_{factura.numero}.pdf'
        )
    except Exception as e:
        flash(f'Error al generar el PDF: {str(e)}', 'danger')
        return redirect(url_for('facturas_compra.detalle', factura_id=factura_id))
