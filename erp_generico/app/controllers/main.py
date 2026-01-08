from flask import Blueprint, render_template, redirect, url_for, jsonify
from flask_login import login_required, current_user
from app.services.producto_service import ProductoService
from app.models.factura import Factura
from app.models.factura_compra import FacturaCompra
from app import db
from sqlalchemy import func, extract
from datetime import datetime, timedelta
import calendar

bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    """Página principal - redirige al login o dashboard"""
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('auth.login'))


@bp.route('/dashboard')
@login_required
def dashboard():
    """Dashboard principal"""
    # Obtener productos con stock bajo
    productos_stock_bajo = ProductoService.obtener_con_stock_bajo()
    
    # Obtener datos de ventas de los últimos 12 meses
    ventas_data = []
    fecha_actual = datetime.now()
    for i in range(11, -1, -1):
        mes = fecha_actual.month - i
        año = fecha_actual.year
        if mes <= 0:
            mes += 12
            año -= 1
        
        total = db.session.query(func.sum(Factura.total)).filter(
            extract('year', Factura.fecha) == año,
            extract('month', Factura.fecha) == mes,
            Factura.estado.in_(['emitida', 'pagada'])
        ).scalar() or 0
        
        mes_nombre = calendar.month_name[mes][:3]
        ventas_data.append({'periodo': f'{mes_nombre} {año}', 'total': float(total)})
    
    # Obtener datos de compras de los últimos 12 meses
    compras_data = []
    for i in range(11, -1, -1):
        mes = fecha_actual.month - i
        año = fecha_actual.year
        if mes <= 0:
            mes += 12
            año -= 1
        
        total = db.session.query(func.sum(FacturaCompra.total)).filter(
            extract('year', FacturaCompra.fecha) == año,
            extract('month', FacturaCompra.fecha) == mes
        ).scalar() or 0
        
        mes_nombre = calendar.month_name[mes][:3]
        compras_data.append({'periodo': f'{mes_nombre} {año}', 'total': float(total)})
    
    context = {
        'productos_stock_bajo': productos_stock_bajo,
        'ventas_mes': len([v for v in ventas_data if v['total'] > 0]),
        'pedidos_pendientes': 0,
        'facturas_pendientes': 0,
        'ventas_data': ventas_data,
        'compras_data': compras_data
    }
    
    return render_template('dashboard.html', **context)
