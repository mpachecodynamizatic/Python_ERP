"""
Script para insertar datos de prueba en la base de datos del ERP
"""
from app import create_app, db
from app.models import Cliente, Proveedor, Producto
from datetime import datetime


def insertar_datos_prueba():
    """Inserta datos de prueba en la base de datos"""
    app = create_app()
    
    with app.app_context():
        # Verificar si ya existen datos
        if Cliente.query.first():
            print("Ya existen datos en la base de datos")
            return
        
        # Clientes de prueba
        clientes = [
            Cliente(
                nombre="Empresa Ejemplo S.L.",
                cif_nif="B12345678",
                direccion="Calle Principal 123",
                codigo_postal="28001",
                ciudad="Madrid",
                pais="España",
                telefono="912345678",
                email="contacto@empresaejemplo.com",
                activo=True,
                notas="Cliente VIP"
            ),
            Cliente(
                nombre="Comercial Pérez S.A.",
                cif_nif="A87654321",
                direccion="Avenida Secundaria 456",
                codigo_postal="08001",
                ciudad="Barcelona",
                pais="España",
                telefono="934567890",
                email="info@comercialperez.com",
                activo=True
            ),
            Cliente(
                nombre="Tech Solutions Ltd.",
                cif_nif="B11223344",
                direccion="Business Park 789",
                codigo_postal="46001",
                ciudad="Valencia",
                pais="España",
                telefono="963456789",
                email="sales@techsolutions.com",
                activo=True
            ),
            Cliente(
                nombre="Distribuciones García",
                cif_nif="B99887766",
                direccion="Polígono Industrial 321",
                codigo_postal="41001",
                ciudad="Sevilla",
                pais="España",
                telefono="954123456",
                email="ventas@distgarcia.com",
                activo=False,
                notas="Cliente inactivo desde diciembre"
            ),
        ]
        
        # Proveedores de prueba
        proveedores = [
            Proveedor(
                nombre="Suministros Industriales S.A.",
                cif_nif="A55443322",
                direccion="Zona Industrial Norte 100",
                codigo_postal="50001",
                ciudad="Zaragoza",
                pais="España",
                telefono="976123456",
                email="pedidos@suministros.com",
                activo=True,
                notas="Proveedor principal de material"
            ),
            Proveedor(
                nombre="Mayorista López e Hijos",
                cif_nif="B33221100",
                direccion="Mercado Central 250",
                codigo_postal="30001",
                ciudad="Murcia",
                pais="España",
                telefono="968234567",
                email="mayorista@lopez.com",
                activo=True
            ),
            Proveedor(
                nombre="Global Supplies Inc.",
                cif_nif="N1234567Z",
                direccion="International Business Center",
                codigo_postal="29001",
                ciudad="Málaga",
                pais="España",
                telefono="952345678",
                email="contact@globalsupplies.com",
                activo=True
            ),
        ]
        
        # Productos de prueba
        productos = [
            Producto(
                codigo="PROD-001",
                nombre="Ordenador Portátil",
                descripcion="Ordenador portátil 15 pulgadas, 16GB RAM, 512GB SSD",
                tipo="inventariable",
                precio=899.99,
                stock_actual=15,
                stock_minimo=5,
                activo=True
            ),
            Producto(
                codigo="PROD-002",
                nombre="Monitor LED 24 pulgadas",
                descripcion="Monitor LED Full HD 24 pulgadas",
                tipo="inventariable",
                precio=189.50,
                stock_actual=25,
                stock_minimo=10,
                activo=True
            ),
            Producto(
                codigo="SERV-001",
                nombre="Consultoría Informática",
                descripcion="Servicio de consultoría por hora",
                tipo="servicio",
                precio=75.00,
                stock_actual=0,
                stock_minimo=0,
                activo=True
            ),
            Producto(
                codigo="PROD-003",
                nombre="Teclado Inalámbrico",
                descripcion="Teclado inalámbrico ergonómico",
                tipo="inventariable",
                precio=45.00,
                stock_actual=3,  # Stock bajo
                stock_minimo=10,
                activo=True
            ),
            Producto(
                codigo="PROD-004",
                nombre="Ratón Óptico",
                descripcion="Ratón óptico con cable USB",
                tipo="inventariable",
                precio=12.50,
                stock_actual=50,
                stock_minimo=20,
                activo=True
            ),
            Producto(
                codigo="PROD-005",
                nombre="Disco Duro Externo 1TB",
                descripcion="Disco duro externo USB 3.0",
                tipo="inventariable",
                precio=65.00,
                stock_actual=2,  # Stock bajo
                stock_minimo=8,
                activo=True
            ),
            Producto(
                codigo="SERV-002",
                nombre="Mantenimiento Anual",
                descripcion="Servicio de mantenimiento anual de equipos",
                tipo="servicio",
                precio=350.00,
                stock_actual=0,
                stock_minimo=0,
                activo=True
            ),
            Producto(
                codigo="PROD-006",
                nombre="Impresora Láser",
                descripcion="Impresora láser monocromática",
                tipo="inventariable",
                precio=225.00,
                stock_actual=8,
                stock_minimo=3,
                activo=True
            ),
        ]
        
        # Insertar en la base de datos
        try:
            for cliente in clientes:
                db.session.add(cliente)
            
            for proveedor in proveedores:
                db.session.add(proveedor)
            
            for producto in productos:
                db.session.add(producto)
            
            db.session.commit()
            
            print("✅ Datos de prueba insertados correctamente:")
            print(f"  - {len(clientes)} clientes")
            print(f"  - {len(proveedores)} proveedores")
            print(f"  - {len(productos)} productos")
            print("\n📊 Estadísticas:")
            print(f"  - Clientes activos: {sum(1 for c in clientes if c.activo)}")
            print(f"  - Productos con stock bajo: {sum(1 for p in productos if p.es_inventariable and p.stock_bajo_minimo)}")
            
        except Exception as e:
            db.session.rollback()
            print(f"❌ Error al insertar datos: {str(e)}")


if __name__ == "__main__":
    insertar_datos_prueba()
