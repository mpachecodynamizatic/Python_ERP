"""
Script para generar templates de compras basados en los de ventas
"""
import os
import shutil

# Diccionarios de mapeo para reemplazos
MAPEOS = {
    # Pedidos
    'pedidos': 'pedidos_compra',
    'Pedidos': 'Pedidos de Compra',
    'Pedido': 'Pedido de Compra',
    'pedido': 'pedido de compra',
    'cliente': 'proveedor',
    'Cliente': 'Proveedor',
    'clientes': 'proveedores',
    'fa-shopping-cart': 'fa-shopping-basket',
    
    # Albaranes
    'albaranes': 'albaranes_compra',
    'Albaranes': 'Albaranes de Compra',
    'Albarán': 'Albarán de Compra',
    'albarán': 'albarán de compra',
    
    # Facturas
    'facturas': 'facturas_compra',
    'Facturas': 'Facturas de Compra',
    'Factura': 'Factura de Compra',
    'factura': 'factura de compra',
}

def reemplazar_contenido(contenido):
    """Reemplaza el contenido según los mapeos"""
    for old, new in MAPEOS.items():
        contenido = contenido.replace(old, new)
    return contenido

def copiar_y_adaptar_template(origen, destino):
    """Copia un template y adapta su contenido para compras"""
    with open(origen, 'r', encoding='utf-8') as f:
        contenido = f.read()
    
    # Reemplazar contenido
    contenido = reemplazar_contenido(contenido)
    
    # Asegurar que el directorio existe
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    
    # Escribir archivo adaptado
    with open(destino, 'w', encoding='utf-8') as f:
        f.write(contenido)
    
    print(f"✓ Creado: {destino}")

# Directorios base
BASE_TEMPLATES = "app/templates"

# Crear templates de pedidos de compra
print("Creando templates de Pedidos de Compra...")
copiar_y_adaptar_template(
    f"{BASE_TEMPLATES}/pedidos/lista.html",
    f"{BASE_TEMPLATES}/pedidos_compra/lista.html"
)
copiar_y_adaptar_template(
    f"{BASE_TEMPLATES}/pedidos/detalle.html",
    f"{BASE_TEMPLATES}/pedidos_compra/detalle.html"
)
copiar_y_adaptar_template(
    f"{BASE_TEMPLATES}/ofertas/crear.html",
    f"{BASE_TEMPLATES}/pedidos_compra/crear.html"
)

# Crear templates de albaranes de compra
print("\nCreando templates de Albaranes de Compra...")
copiar_y_adaptar_template(
    f"{BASE_TEMPLATES}/albaranes/lista.html",
    f"{BASE_TEMPLATES}/albaranes_compra/lista.html"
)
copiar_y_adaptar_template(
    f"{BASE_TEMPLATES}/albaranes/detalle.html",
    f"{BASE_TEMPLATES}/albaranes_compra/detalle.html"
)

# Crear templates de facturas de compra
print("\nCreando templates de Facturas de Compra...")
copiar_y_adaptar_template(
    f"{BASE_TEMPLATES}/facturas/lista.html",
    f"{BASE_TEMPLATES}/facturas_compra/lista.html"
)
copiar_y_adaptar_template(
    f"{BASE_TEMPLATES}/facturas/detalle.html",
    f"{BASE_TEMPLATES}/facturas_compra/detalle.html"
)

print("\n¡Todos los templates de compras han sido generados!")
