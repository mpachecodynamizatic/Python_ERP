# ARQUITECTURA DEL SISTEMA - ERP GENÉRICO

## 1. ARQUITECTURA GENERAL

### 1.1 Patrón de Arquitectura
- **Patrón**: MVC (Model-View-Controller) con Flask
- **Tipo**: Aplicación web monolítica
- **Base de datos**: SQLite
- **Frontend**: HTML5 + Bootstrap (SmartAdmin) + JavaScript/jQuery
- **Backend**: Python 3.x + Flask

```
┌─────────────────────────────────────────────────────────────┐
│                        NAVEGADOR WEB                         │
│  (HTML5 + Bootstrap + SmartAdmin + JavaScript/jQuery)       │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/HTTPS
                         │ JSON/HTML
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                     SERVIDOR FLASK                           │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              CAPA DE PRESENTACIÓN                    │   │
│  │  (Blueprints - Rutas y Vistas)                      │   │
│  │  - Clientes   - Ofertas      - Dashboard            │   │
│  │  - Proveedores - Pedidos     - Reportes            │   │
│  │  - Productos   - Albaranes                          │   │
│  │                - Facturas                            │   │
│  └──────────────────────┬──────────────────────────────┘   │
│                         │                                    │
│  ┌──────────────────────▼──────────────────────────────┐   │
│  │              CAPA DE LÓGICA DE NEGOCIO              │   │
│  │  (Servicios)                                        │   │
│  │  - ClienteService    - DocumentoService             │   │
│  │  - ProveedorService  - StockService                 │   │
│  │  - ProductoService   - ConversionService            │   │
│  └──────────────────────┬──────────────────────────────┘   │
│                         │                                    │
│  ┌──────────────────────▼──────────────────────────────┐   │
│  │            CAPA DE ACCESO A DATOS                   │   │
│  │  (SQLAlchemy ORM - Modelos)                         │   │
│  │  - Cliente        - Oferta                          │   │
│  │  - Proveedor      - Pedido                          │   │
│  │  - Producto       - Albaran                         │   │
│  │                   - Factura                          │   │
│  └──────────────────────┬──────────────────────────────┘   │
└──────────────────────────┼──────────────────────────────────┘
                           ▼
                  ┌────────────────┐
                  │  BASE DE DATOS │
                  │     SQLite     │
                  └────────────────┘
```

---

## 2. ESTRUCTURA DE MÓDULOS

### 2.1 Estructura de Directorios del Proyecto

```
erp_generico/
│
├── app/
│   ├── __init__.py                 # Inicialización de Flask y extensiones
│   │
│   ├── models/                     # Modelos de datos (SQLAlchemy)
│   │   ├── __init__.py
│   │   ├── cliente.py
│   │   ├── proveedor.py
│   │   ├── producto.py
│   │   ├── oferta.py
│   │   ├── pedido.py
│   │   ├── albaran.py
│   │   ├── factura.py
│   │   ├── linea_documento.py
│   │   └── movimiento_stock.py
│   │
│   ├── services/                   # Lógica de negocio
│   │   ├── __init__.py
│   │   ├── cliente_service.py
│   │   ├── proveedor_service.py
│   │   ├── producto_service.py
│   │   ├── documento_service.py
│   │   ├── stock_service.py
│   │   ├── conversion_service.py
│   │   └── pdf_service.py
│   │
│   ├── controllers/                # Blueprints (Rutas y controladores)
│   │   ├── __init__.py
│   │   ├── main.py                 # Dashboard y rutas principales
│   │   ├── clientes.py
│   │   ├── proveedores.py
│   │   ├── productos.py
│   │   ├── ofertas.py
│   │   ├── pedidos.py
│   │   ├── albaranes.py
│   │   ├── facturas.py
│   │   └── api.py                  # API REST (opcional)
│   │
│   ├── templates/                  # Plantillas HTML (Jinja2)
│   │   ├── base.html              # Plantilla base con SmartAdmin
│   │   ├── dashboard.html
│   │   │
│   │   ├── clientes/
│   │   │   ├── lista.html
│   │   │   ├── crear.html
│   │   │   ├── editar.html
│   │   │   └── detalle.html
│   │   │
│   │   ├── proveedores/
│   │   │   ├── lista.html
│   │   │   ├── crear.html
│   │   │   ├── editar.html
│   │   │   └── detalle.html
│   │   │
│   │   ├── productos/
│   │   │   ├── lista.html
│   │   │   ├── crear.html
│   │   │   ├── editar.html
│   │   │   └── detalle.html
│   │   │
│   │   ├── ofertas/
│   │   │   ├── lista.html
│   │   │   ├── crear.html
│   │   │   ├── editar.html
│   │   │   └── detalle.html
│   │   │
│   │   ├── pedidos/
│   │   │   ├── lista.html
│   │   │   ├── crear.html
│   │   │   ├── editar.html
│   │   │   └── detalle.html
│   │   │
│   │   ├── albaranes/
│   │   │   ├── lista.html
│   │   │   ├── crear.html
│   │   │   ├── editar.html
│   │   │   └── detalle.html
│   │   │
│   │   └── facturas/
│   │       ├── lista.html
│   │       ├── crear.html
│   │       ├── editar.html
│   │       └── detalle.html
│   │
│   ├── static/                     # Archivos estáticos (desde plantilla web)
│   │   ├── css/                    # Copiar desde web/css/
│   │   ├── js/                     # Copiar desde web/js/
│   │   ├── img/                    # Copiar desde web/img/
│   │   ├── fonts/                  # Copiar desde web/fonts/
│   │   └── custom/
│   │       ├── css/
│   │       │   └── erp_custom.css
│   │       └── js/
│   │           └── erp_custom.js
│   │
│   ├── forms/                      # WTForms para validación
│   │   ├── __init__.py
│   │   ├── cliente_form.py
│   │   ├── proveedor_form.py
│   │   ├── producto_form.py
│   │   ├── oferta_form.py
│   │   ├── pedido_form.py
│   │   ├── albaran_form.py
│   │   └── factura_form.py
│   │
│   └── utils/                      # Utilidades
│       ├── __init__.py
│       ├── validators.py           # Validadores personalizados
│       ├── helpers.py              # Funciones auxiliares
│       └── constants.py            # Constantes del sistema
│
├── migrations/                     # Migraciones de base de datos (Flask-Migrate)
│
├── tests/                          # Tests unitarios y de integración
│   ├── __init__.py
│   ├── test_models.py
│   ├── test_services.py
│   └── test_controllers.py
│
├── config.py                       # Configuración de la aplicación
├── requirements.txt                # Dependencias de Python
├── run.py                          # Punto de entrada de la aplicación
└── README.md                       # Documentación del proyecto
```

---

## 3. MÓDULOS PRINCIPALES

### 3.1 Módulo de Modelos (app/models/)

**Responsabilidad**: Definición de entidades y relaciones de base de datos.

**Componentes**:
- `cliente.py`: Modelo Cliente
- `proveedor.py`: Modelo Proveedor
- `producto.py`: Modelo Producto
- `oferta.py`: Modelo Oferta y OfertaLinea
- `pedido.py`: Modelo PedidoVenta, PedidoCompra y sus líneas
- `albaran.py`: Modelo Albaran y AlbaranLinea
- `factura.py`: Modelo Factura y FacturaLinea
- `movimiento_stock.py`: Modelo MovimientoStock

**Tecnología**: SQLAlchemy ORM

---

### 3.2 Módulo de Servicios (app/services/)

**Responsabilidad**: Lógica de negocio y operaciones complejas.

#### 3.2.1 ClienteService
- CRUD de clientes
- Validación de CIF/NIF único
- Obtener historial de documentos

#### 3.2.2 ProveedorService
- CRUD de proveedores
- Validación de CIF/NIF único
- Obtener historial de pedidos de compra

#### 3.2.3 ProductoService
- CRUD de productos
- Validación de código único
- Consulta de stock
- Alertas de stock bajo mínimo

#### 3.2.4 DocumentoService
- Gestión de ofertas (crear, editar, consultar)
- Gestión de pedidos de venta y compra
- Gestión de albaranes
- Gestión de facturas
- Cálculo de totales (subtotal, IVA, total)
- Numeración automática de documentos

#### 3.2.5 StockService
- Actualización de stock
- Registro de movimientos
- Validación de stock disponible
- Ajustes de inventario

#### 3.2.6 ConversionService
- Convertir oferta a pedido
- Generar albarán desde pedido
- Generar factura desde albaranes
- Generar factura desde pedido (directo)
- Mantener trazabilidad entre documentos

#### 3.2.7 PDFService
- Generar PDF de ofertas
- Generar PDF de albaranes
- Generar PDF de facturas
- Plantillas personalizables

---

### 3.3 Módulo de Controladores (app/controllers/)

**Responsabilidad**: Manejar peticiones HTTP y renderizar vistas.

#### 3.3.1 Blueprint: main
- Dashboard con KPIs
- Página de inicio
- Búsqueda global

#### 3.3.2 Blueprint: clientes
- `/clientes/` - Lista de clientes
- `/clientes/crear` - Crear cliente
- `/clientes/<id>/editar` - Editar cliente
- `/clientes/<id>/detalle` - Ver detalle de cliente
- `/clientes/<id>/eliminar` - Eliminar cliente

#### 3.3.3 Blueprint: proveedores
- `/proveedores/` - Lista de proveedores
- `/proveedores/crear` - Crear proveedor
- `/proveedores/<id>/editar` - Editar proveedor
- `/proveedores/<id>/detalle` - Ver detalle
- `/proveedores/<id>/eliminar` - Eliminar proveedor

#### 3.3.4 Blueprint: productos
- `/productos/` - Lista de productos
- `/productos/crear` - Crear producto
- `/productos/<id>/editar` - Editar producto
- `/productos/<id>/detalle` - Ver detalle y stock
- `/productos/<id>/eliminar` - Eliminar producto
- `/productos/stock` - Gestión de stock

#### 3.3.5 Blueprint: ofertas
- `/ofertas/` - Lista de ofertas
- `/ofertas/crear` - Crear oferta
- `/ofertas/<id>/editar` - Editar oferta
- `/ofertas/<id>/detalle` - Ver detalle
- `/ofertas/<id>/pdf` - Exportar a PDF
- `/ofertas/<id>/convertir-pedido` - Convertir a pedido

#### 3.3.6 Blueprint: pedidos
- `/pedidos/venta/` - Lista de pedidos de venta
- `/pedidos/venta/crear` - Crear pedido de venta
- `/pedidos/venta/<id>/editar` - Editar pedido
- `/pedidos/venta/<id>/detalle` - Ver detalle
- `/pedidos/venta/<id>/generar-albaran` - Generar albarán
- `/pedidos/venta/<id>/facturar` - Facturar directo
- `/pedidos/compra/` - Lista de pedidos de compra
- `/pedidos/compra/crear` - Crear pedido de compra
- `/pedidos/compra/<id>/recepcionar` - Recepcionar mercancía

#### 3.3.7 Blueprint: albaranes
- `/albaranes/` - Lista de albaranes
- `/albaranes/crear` - Crear albarán
- `/albaranes/<id>/editar` - Editar albarán
- `/albaranes/<id>/detalle` - Ver detalle
- `/albaranes/<id>/pdf` - Exportar a PDF
- `/albaranes/<id>/confirmar` - Confirmar albarán
- `/albaranes/facturar` - Facturar múltiples albaranes

#### 3.3.8 Blueprint: facturas
- `/facturas/` - Lista de facturas
- `/facturas/crear` - Crear factura
- `/facturas/<id>/editar` - Editar factura
- `/facturas/<id>/detalle` - Ver detalle
- `/facturas/<id>/pdf` - Exportar a PDF
- `/facturas/<id>/emitir` - Emitir factura
- `/facturas/<id>/cobrar` - Registrar cobro

#### 3.3.9 Blueprint: api (Opcional para AJAX)
- `/api/clientes/buscar` - Autocompletado de clientes
- `/api/productos/buscar` - Autocompletado de productos
- `/api/productos/<id>/stock` - Consultar stock
- `/api/documentos/<id>/lineas` - Obtener líneas de documento

---

### 3.4 Módulo de Formularios (app/forms/)

**Responsabilidad**: Validación de datos de entrada.

**Tecnología**: Flask-WTF (WTForms)

**Componentes**:
- Formularios para cada entidad con validaciones
- Validadores personalizados (CIF/NIF, email, etc.)
- CSRF protection

---

### 3.5 Módulo de Utilidades (app/utils/)

**Responsabilidad**: Funciones auxiliares y constantes.

#### 3.5.1 validators.py
- Validador de CIF/NIF español
- Validador de email
- Validador de teléfono
- Validador de fechas

#### 3.5.2 helpers.py
- Formateo de números (moneda)
- Formateo de fechas
- Generación de códigos únicos
- Paginación

#### 3.5.3 constants.py
- Estados de documentos
- Tipos de productos
- IVA por defecto
- Configuración general

---

## 4. FLUJO DE DATOS

### 4.1 Flujo de una Petición

```
1. Usuario hace clic en "Crear Cliente"
   ↓
2. Navegador envía GET /clientes/crear
   ↓
3. Controller (clientes.py) recibe petición
   ↓
4. Controller renderiza formulario (templates/clientes/crear.html)
   ↓
5. Usuario completa formulario y envía
   ↓
6. Navegador envía POST /clientes/crear con datos
   ↓
7. Controller recibe datos y valida formulario (forms/cliente_form.py)
   ↓
8. Controller llama a ClienteService.crear_cliente()
   ↓
9. Service valida reglas de negocio (CIF único, etc.)
   ↓
10. Service crea instancia de modelo Cliente
   ↓
11. Service guarda en base de datos (SQLAlchemy commit)
   ↓
12. Service retorna resultado al Controller
   ↓
13. Controller muestra mensaje de éxito y redirige a /clientes/
```

### 4.2 Flujo de Conversión de Documentos

```
OFERTA → PEDIDO
1. Usuario selecciona oferta en estado "Aceptada"
2. Clic en "Convertir a Pedido"
3. ConversionService.oferta_a_pedido(oferta_id)
4. Service crea nuevo Pedido con datos de Oferta
5. Service copia todas las líneas
6. Service actualiza estado de Oferta a "Convertida"
7. Service guarda Pedido y retorna
8. Controller redirige a detalle del nuevo Pedido

PEDIDO → ALBARÁN
1. Usuario selecciona pedido y cantidades a servir
2. Clic en "Generar Albarán"
3. ConversionService.pedido_a_albaran(pedido_id, cantidades)
4. Service crea nuevo Albarán
5. Service copia líneas con cantidades especificadas
6. StockService.descontar_stock() para cada producto inventariable
7. Service actualiza cantidades servidas en Pedido
8. Service actualiza estado de Pedido (Parcial/Servido)
9. Service guarda Albarán y retorna
10. Controller redirige a detalle del Albarán

ALBARÁN → FACTURA
1. Usuario selecciona uno o más albaranes
2. Clic en "Facturar"
3. ConversionService.albaranes_a_factura([albaran_ids])
4. Service valida que todos sean del mismo cliente
5. Service crea nueva Factura
6. Service agrupa todas las líneas de albaranes
7. Service actualiza estado de Albaranes a "Facturado"
8. Service asigna número de factura
9. Service guarda Factura y retorna
10. Controller redirige a detalle de Factura
```

---

## 5. TECNOLOGÍAS Y DEPENDENCIAS

### 5.1 Backend (requirements.txt)

```
Flask==3.0.0
Flask-SQLAlchemy==3.0.5
Flask-WTF==1.2.1
Flask-Migrate==4.0.5
WTForms==3.1.1
ReportLab==4.0.7              # Para generación de PDF
python-dateutil==2.8.2
```

### 5.2 Frontend

- **Bootstrap 3.x** (de SmartAdmin)
- **jQuery 3.x**
- **DataTables** (para tablas con paginación y búsqueda)
- **Select2** (para autocompletado de selects)
- **SmartAdmin Template** (plantilla base)

### 5.3 Base de Datos

- **SQLite 3**
- Almacenada en: `instance/erp.db`

---

## 6. CONFIGURACIÓN

### 6.1 Configuración de Flask (config.py)

```python
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///erp.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Paginación
    ITEMS_PER_PAGE = 25
    
    # IVA por defecto
    IVA_DEFECTO = 21.0
    
    # Configuración de empresa
    EMPRESA_NOMBRE = "Mi Empresa S.L."
    EMPRESA_CIF = "B12345678"
    EMPRESA_DIRECCION = "Calle Ejemplo, 123"
    EMPRESA_CIUDAD = "Madrid"
    EMPRESA_CP = "28001"
    EMPRESA_TELEFONO = "912345678"
    EMPRESA_EMAIL = "info@miempresa.com"
```

---

## 7. SEGURIDAD

### 7.1 Medidas de Seguridad Implementadas

1. **CSRF Protection**: Flask-WTF proporciona tokens CSRF en formularios
2. **SQL Injection Prevention**: SQLAlchemy ORM previene inyección SQL
3. **Input Validation**: WTForms valida todas las entradas
4. **XSS Prevention**: Jinja2 escapa automáticamente variables
5. **Secret Key**: Para sesiones y cookies seguras

---

## 8. ESCALABILIDAD FUTURA

### 8.1 Posibles Mejoras

1. **Autenticación y Autorización**:
   - Flask-Login para gestión de usuarios
   - Roles y permisos

2. **API RESTful**:
   - Flask-RESTful o Flask-Smorest
   - Consumir desde aplicaciones móviles

3. **Base de Datos**:
   - Migrar a PostgreSQL o MySQL para producción
   - Mayor concurrencia y rendimiento

4. **Caché**:
   - Flask-Caching para consultas frecuentes
   - Redis para caché distribuida

5. **Mensajería Asíncrona**:
   - Celery para tareas en segundo plano
   - Generación de PDFs, envío de emails

6. **Contabilidad**:
   - Módulo de contabilidad integrado
   - Libro diario, mayor, balances

7. **Multi-empresa**:
   - Soporte para múltiples empresas
   - Datos segregados por empresa

---

## 9. DEPLOYMENT

### 9.1 Desarrollo

```bash
# Configurar entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Inicializar base de datos
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# Ejecutar aplicación
python run.py
```

### 9.2 Producción (Ejemplo con Gunicorn)

```bash
# Instalar Gunicorn
pip install gunicorn

# Ejecutar con Gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 run:app
```

---

## 10. DIAGRAMAS

### 10.1 Diagrama de Componentes

```
┌──────────────────────────────────────────────────────────┐
│                    NAVEGADOR                              │
├──────────────────────────────────────────────────────────┤
│  Templates (Jinja2) + SmartAdmin + DataTables + Select2 │
└────────────────────────┬─────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────┐
│                 CONTROLLERS (Blueprints)                  │
├──────────────────────────────────────────────────────────┤
│  main │ clientes │ proveedores │ productos │ documentos  │
└────────────────────────┬─────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────┐
│                     SERVICES                              │
├──────────────────────────────────────────────────────────┤
│  ClienteService │ ProductoService │ DocumentoService     │
│  ProveedorService │ StockService │ ConversionService     │
└────────────────────────┬─────────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────────┐
│                 MODELS (SQLAlchemy ORM)                   │
├──────────────────────────────────────────────────────────┤
│  Cliente │ Proveedor │ Producto │ Oferta │ Pedido       │
│  Albaran │ Factura │ MovimientoStock                     │
└────────────────────────┬─────────────────────────────────┘
                         │
                         ▼
                  ┌──────────────┐
                  │    SQLite    │
                  └──────────────┘
```

---

## CONCLUSIÓN

Esta arquitectura proporciona:

✅ **Separación de responsabilidades**: MVC bien definido  
✅ **Escalabilidad**: Fácil añadir nuevos módulos  
✅ **Mantenibilidad**: Código organizado y modular  
✅ **Reutilización**: Servicios compartidos entre controllers  
✅ **Testabilidad**: Cada capa puede testearse independientemente  
✅ **Flexibilidad**: Fácil cambiar tecnologías específicas  
