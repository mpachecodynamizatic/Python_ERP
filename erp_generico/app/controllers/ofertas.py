"""
Controlador de Ofertas
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, send_file
from flask_login import login_required
from datetime import datetime
from app import db
from app.models.oferta import Oferta
from app.models.cliente import Cliente
from app.models.producto import Producto
from app.services.oferta_service import OfertaService
from app.services.pdf_service import PDFService
from app.forms.documento_form import OfertaForm

ofertas_bp = Blueprint('ofertas', __name__, url_prefix='/ofertas')


@ofertas_bp.route('/')
def lista():
    """Lista de ofertas"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    estado = request.args.get('estado', '')
    
    if search:
        ofertas = OfertaService.buscar(search, page=page, per_page=25)
    else:
        ofertas = OfertaService.obtener_todas(page=page, per_page=25, estado=estado if estado else None)
    
    return render_template('ofertas/lista.html', ofertas=ofertas, search=search, estado_filtro=estado)


@ofertas_bp.route('/crear', methods=['GET', 'POST'])
def crear():
    """Crear nueva oferta"""
    if request.method == 'GET':
        # GET: Mostrar formulario
        clientes = Cliente.query.filter_by(activo=True).order_by(Cliente.nombre).all()
        productos = Producto.query.filter_by(activo=True).order_by(Producto.nombre).all()
        # Convertir productos a formato JSON para el template
        productos_json = [{
            'id': p.id,
            'codigo': p.codigo,
            'nombre': p.nombre,
            'precio_venta': float(p.precio)
        } for p in productos]
        return render_template('ofertas/crear.html', clientes=clientes, productos=productos_json)
    
    # POST: Procesar formulario
    try:
        # Obtener datos de las líneas desde el formulario (JSON)
        lineas_json = request.form.get('lineas_json', '[]')
        import json
        lineas_datos = json.loads(lineas_json)
        
        if not lineas_datos:
            flash('Debe agregar al menos una línea a la oferta', 'danger')
            clientes = Cliente.query.filter_by(activo=True).order_by(Cliente.nombre).all()
            productos = Producto.query.filter_by(activo=True).order_by(Producto.nombre).all()
            productos_json = [{'id': p.id, 'codigo': p.codigo, 'nombre': p.nombre, 'precio_venta': float(p.precio)} for p in productos]
            return render_template('ofertas/crear.html', clientes=clientes, productos=productos_json)
        
        # Preparar datos de la oferta
        datos_oferta = {
            'cliente_id': int(request.form.get('cliente_id')),
            'fecha': datetime.strptime(request.form.get('fecha'), '%Y-%m-%d').date(),
            'fecha_validez': datetime.strptime(request.form.get('fecha_validez'), '%Y-%m-%d').date(),
            'estado': 'borrador',
            'descuento_porcentaje': 0,
            'iva_porcentaje': 21,
            'observaciones': request.form.get('observaciones', '')
        }
        
        # Crear oferta
        oferta = OfertaService.crear(datos_oferta, lineas_datos)
        
        flash(f'Oferta {oferta.numero} creada correctamente', 'success')
        return redirect(url_for('ofertas.detalle', oferta_id=oferta.id))
        
    except Exception as e:
        flash(f'Error al crear la oferta: {str(e)}', 'danger')
        clientes = Cliente.query.filter_by(activo=True).order_by(Cliente.nombre).all()
        productos = Producto.query.filter_by(activo=True).order_by(Producto.nombre).all()
        productos_json = [{'id': p.id, 'codigo': p.codigo, 'nombre': p.nombre, 'precio_venta': float(p.precio)} for p in productos]
        return render_template('ofertas/crear.html', clientes=clientes, productos=productos_json)


@ofertas_bp.route('/<int:oferta_id>')
def detalle(oferta_id):
    """Detalle de oferta"""
    oferta = OfertaService.obtener_por_id(oferta_id)
    if not oferta:
        flash('Oferta no encontrada', 'danger')
        return redirect(url_for('ofertas.lista'))
    
    return render_template('ofertas/detalle.html', oferta=oferta)


@ofertas_bp.route('/<int:oferta_id>/editar', methods=['GET', 'POST'])
def editar(oferta_id):
    """Editar oferta"""
    oferta = OfertaService.obtener_por_id(oferta_id)
    if not oferta:
        flash('Oferta no encontrada', 'danger')
        return redirect(url_for('ofertas.lista'))
    
    form = OfertaForm(obj=oferta)
    
    # Cargar clientes activos
    form.cliente_id.choices = [(0, 'Seleccione un cliente...')] + [
        (c.id, c.nombre) for c in Cliente.query.filter_by(activo=True).order_by(Cliente.nombre).all()
    ]
    
    if form.validate_on_submit():
        try:
            # Obtener datos de las líneas desde el formulario
            lineas_json = request.form.get('lineas_json', '[]')
            import json
            lineas_datos = json.loads(lineas_json)
            
            if not lineas_datos:
                flash('Debe agregar al menos una línea a la oferta', 'danger')
                return render_template('ofertas/editar.html', form=form, oferta=oferta, productos=Producto.query.filter_by(activo=True).all())
            
            # Preparar datos
            datos_oferta = {
                'cliente_id': form.cliente_id.data,
                'fecha': form.fecha.data,
                'fecha_validez': form.fecha_validez.data,
                'estado': form.estado.data,
                'descuento_porcentaje': form.descuento_porcentaje.data or 0,
                'iva_porcentaje': form.iva_porcentaje.data,
                'observaciones': form.observaciones.data
            }
            
            # Actualizar oferta
            oferta = OfertaService.actualizar(oferta_id, datos_oferta, lineas_datos)
            
            flash(f'Oferta {oferta.numero} actualizada correctamente', 'success')
            return redirect(url_for('ofertas.detalle', oferta_id=oferta.id))
            
        except Exception as e:
            flash(f'Error al actualizar la oferta: {str(e)}', 'danger')
    
    clientes = Cliente.query.filter_by(activo=True).order_by(Cliente.nombre).all()
    productos = Producto.query.filter_by(activo=True).order_by(Producto.nombre).all()
    # Convertir productos a formato JSON para el template
    productos_json = [{
        'id': p.id,
        'codigo': p.codigo,
        'nombre': p.nombre,
        'precio_venta': float(p.precio)
    } for p in productos]
    return render_template('ofertas/editar.html', form=form, oferta=oferta, clientes=clientes, productos=productos_json)


@ofertas_bp.route('/<int:oferta_id>/eliminar', methods=['POST'])
def eliminar(oferta_id):
    """Eliminar oferta"""
    try:
        OfertaService.eliminar(oferta_id)
        flash('Oferta eliminada correctamente', 'success')
    except Exception as e:
        flash(f'Error al eliminar la oferta: {str(e)}', 'danger')
    
    return redirect(url_for('ofertas.lista'))


@ofertas_bp.route('/<int:oferta_id>/cambiar_estado/<estado>', methods=['POST'])
def cambiar_estado(oferta_id, estado):
    """Cambiar estado de oferta"""
    try:
        oferta = OfertaService.cambiar_estado(oferta_id, estado)
        flash(f'Estado cambiado a {oferta.estado}', 'success')
    except Exception as e:
        flash(f'Error al cambiar el estado: {str(e)}', 'danger')
    
    return redirect(url_for('ofertas.detalle', oferta_id=oferta_id))


@ofertas_bp.route('/api/buscar')
def api_buscar():
    """API para buscar ofertas"""
    termino = request.args.get('q', '')
    if len(termino) < 2:
        return jsonify([])
    
    ofertas = Oferta.query.filter(Oferta.numero.ilike(f'%{termino}%')).limit(10).all()
    return jsonify([{'id': o.id, 'numero': o.numero, 'cliente': o.cliente.nombre} for o in ofertas])


@ofertas_bp.route('/<int:oferta_id>/pdf')
@login_required
def generar_pdf(oferta_id):
    """Generar PDF de la oferta"""
    try:
        oferta = Oferta.query.get_or_404(oferta_id)
        pdf_buffer = PDFService.generar_oferta(oferta)
        
        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=False,
            download_name=f'Oferta_{oferta.numero}.pdf'
        )
    except Exception as e:
        flash(f'Error al generar el PDF: {str(e)}', 'danger')
        return redirect(url_for('ofertas.detalle', oferta_id=oferta_id))
