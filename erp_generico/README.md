# ERP Genérico - Sistema de Gestión Empresarial

Sistema ERP completo desarrollado en Flask con SQLite para gestión de clientes, proveedores, productos y documentos comerciales.

## 🎯 Características Principales

### Gestión de Clientes y Proveedores
- ✅ CRUD completo (Crear, Leer, Actualizar, Eliminar)
- ✅ Validación de CIF/NIF español
- ✅ Búsqueda y filtrado
- ✅ Estados activo/inactivo
- ✅ Gestión de datos de contacto y direcciones

### Gestión de Productos
- ✅ CRUD de productos
- ✅ Tipos: Inventariable y Servicio
- ✅ Control de stock (mínimos y actuales)
- ✅ Alertas de stock bajo
- ✅ Búsqueda por código o nombre

### Gestión de Documentos (En desarrollo)
- 📋 Ofertas comerciales
- 📋 Pedidos
- 📋 Albaranes de entrega
- 📋 Facturas
- 📋 Conversión automática entre documentos

## 🚀 Instalación

### Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   cd erp_generico
   ```

2. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

3. **Inicializar la base de datos**
   ```bash
   python -m flask --app run.py db init
   python -m flask --app run.py db migrate -m "Creación inicial"
   python -m flask --app run.py db upgrade
   ```

4. **Insertar datos de prueba (opcional)**
   ```bash
   python insertar_datos_prueba.py
   ```

5. **Ejecutar la aplicación**
   ```bash
   python run.py
   ```

6. **Abrir en el navegador**
   - Acceder a: `http://127.0.0.1:5000`
   - O: `http://localhost:5000`

## 📦 Estructura del Proyecto

```
erp_generico/
├── app/
│   ├── __init__.py          # Inicialización de Flask
│   ├── controllers/         # Controladores (rutas)
│   │   ├── main.py         # Dashboard
│   │   ├── clientes.py     # Gestión de clientes
│   │   ├── proveedores.py  # Gestión de proveedores
│   │   └── productos.py    # Gestión de productos
│   ├── models/             # Modelos de base de datos
│   │   ├── cliente.py
│   │   ├── proveedor.py
│   │   └── producto.py
│   ├── services/           # Lógica de negocio
│   │   ├── cliente_service.py
│   │   ├── proveedor_service.py
│   │   └── producto_service.py
│   ├── forms/              # Formularios WTForms
│   │   ├── cliente_form.py
│   │   ├── proveedor_form.py
│   │   └── producto_form.py
│   ├── utils/              # Utilidades
│   │   ├── validators.py   # Validadores personalizados
│   │   ├── helpers.py      # Funciones auxiliares
│   │   └── constants.py    # Constantes del sistema
│   ├── templates/          # Plantillas HTML
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── clientes/
│   │   ├── proveedores/
│   │   └── productos/
│   └── static/             # Archivos estáticos (CSS, JS, imágenes)
├── instance/               # Base de datos SQLite
│   └── erp.db
├── migrations/             # Migraciones de base de datos
├── config.py               # Configuración
├── run.py                  # Punto de entrada
├── requirements.txt        # Dependencias
└── README.md              # Este archivo
```

## 🔧 Tecnologías Utilizadas

### Backend
- **Flask 3.0.0** - Framework web
- **SQLAlchemy 3.0.5** - ORM para base de datos
- **Flask-Migrate 4.0.5** - Gestión de migraciones
- **WTForms 3.1.1** - Validación de formularios
- **SQLite 3** - Base de datos

### Frontend
- **Bootstrap 3** - Framework CSS
- **jQuery 2.1.1** - Biblioteca JavaScript
- **SmartAdmin Template** - Plantilla de administración
- **Font Awesome** - Iconos

## 📊 Funcionalidades Disponibles

### Clientes (✅ Implementado)
- ✅ Listar clientes con paginación
- ✅ Crear nuevo cliente
- ✅ Ver detalle de cliente
- ✅ Editar cliente
- ✅ Eliminar cliente
- ✅ Buscar clientes
- ✅ Filtrar activos/inactivos

### Proveedores (✅ Implementado)
- ✅ Listar proveedores con paginación
- ✅ Crear nuevo proveedor
- ✅ Ver detalle de proveedor
- ✅ Editar proveedor
- ✅ Eliminar proveedor
- ✅ Buscar proveedores
- ✅ Filtrar activos/inactivos

### Productos (✅ Implementado)
- ✅ Listar productos con paginación
- ✅ Crear nuevo producto
- ✅ Ver detalle de producto
- ✅ Editar producto
- ✅ Eliminar producto
- ✅ Buscar productos
- ✅ Alertas de stock bajo
- ✅ Diferenciar inventariables/servicios

### Dashboard (✅ Implementado)
- ✅ Resumen de estadísticas
- ✅ Alertas de stock bajo
- ✅ Widgets informativos

## 🔄 Próximas Funcionalidades

### Documentos Comerciales
- 📋 Gestión de Ofertas
- 📋 Gestión de Pedidos
- 📋 Gestión de Albaranes
- 📋 Gestión de Facturas
- 📋 Conversión: Oferta → Pedido → Albarán → Factura
- 📋 Generación de PDF

### Control de Stock
- 📋 Movimientos de stock (entrada/salida)
- 📋 Ajustes de inventario
- 📋 Historial de movimientos

### Informes y Estadísticas
- 📋 Informe de ventas
- 📋 Informe de compras
- 📋 Estadísticas por cliente
- 📋 Estadísticas por producto
- 📋 Gráficos y dashboards avanzados

## 🎨 Interfaz de Usuario

La aplicación utiliza el template **SmartAdmin**, que proporciona:
- Diseño responsive (adaptable a móviles)
- Menú lateral colapsable
- Interfaz moderna y limpia
- Iconos Font Awesome
- Componentes Bootstrap

## 🔐 Configuración

El archivo `config.py` contiene la configuración del sistema:

```python
# Configuración de la empresa
NOMBRE_EMPRESA = 'Mi Empresa S.L.'
CIF_EMPRESA = 'B12345678'

# Configuración fiscal
IVA_DEFECTO = 21.0

# Configuración de paginación
ITEMS_PER_PAGE = 25

# Base de datos
SQLALCHEMY_DATABASE_URI = 'sqlite:///erp.db'
```

## 📝 Datos de Prueba

El script `insertar_datos_prueba.py` crea:
- 4 clientes de ejemplo (3 activos, 1 inactivo)
- 3 proveedores de ejemplo
- 8 productos de ejemplo (6 inventariables, 2 servicios)
- Algunos productos con stock bajo para probar alertas

## 🐛 Solución de Problemas

### Error: "Base de datos no encontrada"
```bash
# Reinicializar la base de datos
python -m flask --app run.py db init
python -m flask --app run.py db migrate -m "Init"
python -m flask --app run.py db upgrade
```

### Error: "Puerto 5000 ya en uso"
```bash
# Cambiar el puerto en run.py
app.run(debug=True, port=5001)
```

### Error: "Módulo no encontrado"
```bash
# Reinstalar dependencias
pip install -r requirements.txt
```

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo licencia MIT.

## 👨‍💻 Desarrollo

### Arquitectura
- **Patrón MVC**: Modelo-Vista-Controlador
- **Capa de Servicios**: Lógica de negocio separada
- **ORM**: SQLAlchemy para abstracción de base de datos
- **Templates**: Jinja2 para renderizado HTML

### Buenas Prácticas Implementadas
- ✅ Separación de responsabilidades
- ✅ Validación en frontend y backend
- ✅ Manejo de errores
- ✅ Mensajes flash para feedback al usuario
- ✅ Código documentado
- ✅ Estructura escalable

## 📞 Contacto y Soporte

Para preguntas, sugerencias o reportar errores, por favor contacta con el equipo de desarrollo.

---

**Versión**: 1.0.0  
**Fecha**: Enero 2026  
**Estado**: En Desarrollo Activo
