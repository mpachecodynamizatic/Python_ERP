"""
Controlador de Facturas
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, send_file
from flask_login import login_required
from app import db
from app.models.factura import Factura
from app.models.albaran import Albaran
from app.models.pedido import Pedido
from app.models.cliente import Cliente
from app.models.producto import Producto
from app.services.factura_service import FacturaService
from app.services.pdf_service import PDFService
from app.forms.documento_form import FacturaForm

facturas_bp = Blueprint('facturas', __name__, url_prefix='/facturas')


@facturas_bp.route('/')
def lista():
    """Lista de facturas"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    estado = request.args.get('estado', '')
    
    if search:
        facturas = FacturaService.buscar(search, page=page, per_page=25)
    else:
        facturas = FacturaService.obtener_todas(page=page, per_page=25, estado=estado if estado else None)
    
    return render_template('facturas/lista.html', facturas=facturas, search=search, estado_filtro=estado)


@facturas_bp.route('/crear', methods=['GET', 'POST'])
def crear():
    """Crear nueva factura"""
    form = FacturaForm()
    
    form.cliente_id.choices = [(0, 'Seleccione un cliente...')] + [
        (c.id, c.nombre) for c in Cliente.query.filter_by(activo=True).order_by(Cliente.nombre).all()
    ]
    form.pedido_id.choices = [(0, 'Sin pedido origen')] + [
        (p.id, f'{p.numero} - {p.cliente.nombre}') for p in Pedido.query.filter(Pedido.estado.in_(['pendiente', 'en_preparacion', 'enviado', 'entregado'])).order_by(Pedido.fecha.desc()).all()
    ]
    form.albaran_id.choices = [(0, 'Sin albarán origen')] + [
        (a.id, f'{a.numero} - {a.cliente.nombre}') for a in Albaran.query.filter_by(estado='entregado').order_by(Albaran.fecha.desc()).all()
    ]
    
    if form.validate_on_submit():
        try:
            import json
            lineas_json = request.form.get('lineas_json', '[]')
            lineas_datos = json.loads(lineas_json)
            
            if not lineas_datos:
                flash('Debe agregar al menos una línea a la factura', 'danger')
                return render_template('facturas/crear.html', form=form, productos=Producto.query.filter_by(activo=True).all())
            
            datos_factura = {
                'cliente_id': form.cliente_id.data,
                'pedido_id': form.pedido_id.data if form.pedido_id.data > 0 else None,
                'albaran_id': form.albaran_id.data if form.albaran_id.data > 0 else None,
                'fecha': form.fecha.data,
                'fecha_vencimiento': form.fecha_vencimiento.data,
                'estado': form.estado.data,
                'forma_pago': form.forma_pago.data,
                'descuento_porcentaje': form.descuento_porcentaje.data or 0,
                'iva_porcentaje': form.iva_porcentaje.data,
                'observaciones': form.observaciones.data
            }
            
            factura = FacturaService.crear(datos_factura, lineas_datos)
            flash(f'Factura {factura.numero} creada correctamente', 'success')
            return redirect(url_for('facturas.detalle', factura_id=factura.id))
            
        except Exception as e:
            flash(f'Error al crear la factura: {str(e)}', 'danger')
    
    productos = Producto.query.filter_by(activo=True).order_by(Producto.nombre).all()
    return render_template('facturas/crear.html', form=form, productos=productos)


@facturas_bp.route('/crear_desde_albaran/<int:albaran_id>', methods=['GET', 'POST'])
def crear_desde_albaran(albaran_id):
    """Crear factura desde albarán"""
    try:
        factura = FacturaService.crear_desde_albaran(albaran_id)
        flash(f'Factura {factura.numero} creada desde albarán correctamente', 'success')
        return redirect(url_for('facturas.detalle', factura_id=factura.id))
    except Exception as e:
        flash(f'Error al crear la factura: {str(e)}', 'danger')
        return redirect(url_for('albaranes.detalle', albaran_id=albaran_id))


@facturas_bp.route('/crear_desde_pedido/<int:pedido_id>', methods=['GET', 'POST'])
def crear_desde_pedido(pedido_id):
    """Crear factura desde pedido (sin albarán)"""
    try:
        factura = FacturaService.crear_desde_pedido(pedido_id)
        flash(f'Factura {factura.numero} creada desde pedido correctamente', 'success')
        return redirect(url_for('facturas.detalle', factura_id=factura.id))
    except Exception as e:
        flash(f'Error al crear la factura: {str(e)}', 'danger')
        return redirect(url_for('pedidos.detalle', pedido_id=pedido_id))


@facturas_bp.route('/<int:factura_id>')
def detalle(factura_id):
    """Detalle de factura"""
    factura = FacturaService.obtener_por_id(factura_id)
    if not factura:
        flash('Factura no encontrada', 'danger')
        return redirect(url_for('facturas.lista'))
    
    return render_template('facturas/detalle.html', factura=factura)


@facturas_bp.route('/<int:factura_id>/editar', methods=['GET', 'POST'])
def editar(factura_id):
    """Editar factura"""
    factura = FacturaService.obtener_por_id(factura_id)
    if not factura:
        flash('Factura no encontrada', 'danger')
        return redirect(url_for('facturas.lista'))
    
    form = FacturaForm(obj=factura)
    form.cliente_id.choices = [(0, 'Seleccione un cliente...')] + [
        (c.id, c.nombre) for c in Cliente.query.filter_by(activo=True).order_by(Cliente.nombre).all()
    ]
    form.pedido_id.choices = [(0, 'Sin pedido origen')] + [
        (p.id, f'{p.numero} - {p.cliente.nombre}') for p in Pedido.query.filter(Pedido.estado.in_(['pendiente', 'en_preparacion', 'enviado', 'entregado'])).order_by(Pedido.fecha.desc()).all()
    ]
    form.albaran_id.choices = [(0, 'Sin albarán origen')] + [
        (a.id, f'{a.numero} - {a.cliente.nombre}') for a in Albaran.query.filter_by(estado='entregado').order_by(Albaran.fecha.desc()).all()
    ]
    
    if form.validate_on_submit():
        try:
            import json
            lineas_json = request.form.get('lineas_json', '[]')
            lineas_datos = json.loads(lineas_json)
            
            if not lineas_datos:
                flash('Debe agregar al menos una línea a la factura', 'danger')
                return render_template('facturas/editar.html', form=form, factura=factura, productos=Producto.query.filter_by(activo=True).all())
            
            datos_factura = {
                'cliente_id': form.cliente_id.data,
                'pedido_id': form.pedido_id.data if form.pedido_id.data > 0 else None,
                'albaran_id': form.albaran_id.data if form.albaran_id.data > 0 else None,
                'fecha': form.fecha.data,
                'fecha_vencimiento': form.fecha_vencimiento.data,
                'estado': form.estado.data,
                'forma_pago': form.forma_pago.data,
                'descuento_porcentaje': form.descuento_porcentaje.data or 0,
                'iva_porcentaje': form.iva_porcentaje.data,
                'observaciones': form.observaciones.data
            }
            
            factura = FacturaService.actualizar(factura_id, datos_factura, lineas_datos)
            flash(f'Factura {factura.numero} actualizada correctamente', 'success')
            return redirect(url_for('facturas.detalle', factura_id=factura.id))
            
        except Exception as e:
            flash(f'Error al actualizar la factura: {str(e)}', 'danger')
    
    productos = Producto.query.filter_by(activo=True).order_by(Producto.nombre).all()
    return render_template('facturas/editar.html', form=form, factura=factura, productos=productos)


@facturas_bp.route('/<int:factura_id>/eliminar', methods=['POST'])
def eliminar(factura_id):
    """Eliminar factura"""
    try:
        FacturaService.eliminar(factura_id)
        flash('Factura eliminada correctamente', 'success')
    except Exception as e:
        flash(f'Error al eliminar la factura: {str(e)}', 'danger')
    
    return redirect(url_for('facturas.lista'))


@facturas_bp.route('/<int:factura_id>/cambiar_estado/<estado>', methods=['POST'])
def cambiar_estado(factura_id, estado):
    """Cambiar estado de factura"""
    try:
        factura = FacturaService.cambiar_estado(factura_id, estado)
        flash(f'Estado cambiado a {factura.estado}', 'success')
    except Exception as e:
        flash(f'Error al cambiar el estado: {str(e)}', 'danger')
    
    return redirect(url_for('facturas.detalle', factura_id=factura_id))


@facturas_bp.route('/<int:factura_id>/registrar_pago', methods=['POST'])
def registrar_pago(factura_id):
    """Registrar pago en factura"""
    try:
        importe = float(request.form.get('importe', 0))
        factura = FacturaService.registrar_pago(factura_id, importe)
        flash(f'Pago de {importe:.2f}€ registrado correctamente', 'success')
    except Exception as e:
        flash(f'Error al registrar el pago: {str(e)}', 'danger')
    
    return redirect(url_for('facturas.detalle', factura_id=factura_id))


@facturas_bp.route('/api/buscar')
def api_buscar():
    """API para buscar facturas"""
    termino = request.args.get('q', '')
    if len(termino) < 2:
        return jsonify([])
    
    facturas = Factura.query.filter(Factura.numero.ilike(f'%{termino}%')).limit(10).all()
    return jsonify([{'id': f.id, 'numero': f.numero, 'cliente': f.cliente.nombre} for f in facturas])


@facturas_bp.route('/<int:factura_id>/pdf')
@login_required
def generar_pdf(factura_id):
    """Generar PDF de la factura"""
    try:
        factura = Factura.query.get_or_404(factura_id)
        pdf_buffer = PDFService.generar_factura(factura)
        
        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=False,
            download_name=f'Factura_{factura.numero}.pdf'
        )
    except Exception as e:
        flash(f'Error al generar el PDF: {str(e)}', 'danger')
        return redirect(url_for('facturas.detalle', factura_id=factura_id))
