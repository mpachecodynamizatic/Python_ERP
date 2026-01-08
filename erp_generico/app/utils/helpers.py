from datetime import datetime


def format_currency(valor):
    """Formatea un número como moneda"""
    try:
        return f"{float(valor):,.2f} €".replace(',', 'X').replace('.', ',').replace('X', '.')
    except (ValueError, TypeError):
        return "0,00 €"


def format_date(fecha, formato='%d/%m/%Y'):
    """Formatea una fecha"""
    if isinstance(fecha, str):
        try:
            fecha = datetime.strptime(fecha, '%Y-%m-%d')
        except ValueError:
            return fecha
    
    if isinstance(fecha, datetime):
        return fecha.strftime(formato)
    
    return fecha


def generar_numero_documento(prefijo, modelo, campo_numero='numero'):
    """Genera un número único para un documento"""
    from app import db
    
    ultimo = db.session.query(db.func.max(getattr(modelo, campo_numero))).scalar()
    
    if ultimo:
        # Extraer el número del formato PREFIJO-0001
        try:
            numero = int(ultimo.split('-')[1]) + 1
        except (IndexError, ValueError):
            numero = 1
    else:
        numero = 1
    
    return f"{prefijo}-{numero:04d}"
