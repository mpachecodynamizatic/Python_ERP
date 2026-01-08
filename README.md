# 🏢 DISEÑO ERP GENÉRICO

## Sistema de Planificación de Recursos Empresariales

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/SQLite-3-orange.svg)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Sistema ERP completo para gestión de clientes, proveedores, productos y ciclo documental comercial (ofertas, pedidos, albaranes y facturas).

---

## 📑 ÍNDICE

- [Características](#-características)
- [Documentación](#-documentación)
- [Tecnologías](#-tecnologías)
- [Inicio Rápido](#-inicio-rápido)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Capturas de Pantalla](#-capturas-de-pantalla)
- [Contribuir](#-contribuir)
- [Licencia](#-licencia)

---

## ✨ CARACTERÍSTICAS

### Módulos Principales

- ✅ **Gestión de Clientes**: CRUD completo, historial de documentos, búsqueda avanzada
- ✅ **Gestión de Proveedores**: CRUD completo, pedidos de compra asociados
- ✅ **Gestión de Productos**: Productos inventariables y servicios, control de stock
- ✅ **Ofertas Comerciales**: Crear, editar, convertir a pedido, exportar PDF
- ✅ **Pedidos de Venta**: Gestión completa, conversión a albarán
- ✅ **Pedidos de Compra**: Gestión de compras, recepción de mercancía
- ✅ **Albaranes**: Generación desde pedidos, control de entregas
- ✅ **Facturas**: Generación desde albaranes/pedidos, control de cobros
- ✅ **Control de Stock**: Movimientos automáticos, trazabilidad, ajustes

### Flujo de Trabajo

```
┌─────────┐      ┌─────────┐      ┌─────────┐      ┌─────────┐
│ OFERTA  │ ───▶ │ PEDIDO  │ ───▶ │ ALBARÁN │ ───▶ │ FACTURA │
└─────────┘      └─────────┘      └─────────┘      └─────────┘
    ↑                                                     ↑
    │                                                     │
    └─────────────────── Trazabilidad ───────────────────┘
```

### Características Técnicas

- 🎨 **Interfaz Moderna**: SmartAdmin template, responsive design
- 💾 **Base de Datos**: SQLite, sin configuración compleja
- 🔒 **Seguridad**: CSRF protection, validación de datos, prevención SQL injection
- 📊 **Dashboard**: KPIs en tiempo real, gráficos de ventas
- 🔍 **Búsqueda**: Filtros avanzados, autocompletado
- 📄 **Exportación**: PDF para documentos, Excel para listados
- 🔄 **Auditoría**: Registro automático de cambios

---

## 📚 DOCUMENTACIÓN

Este proyecto incluye documentación completa y detallada:

### 📖 Documentos Principales

| Documento | Descripción | Páginas |
|-----------|-------------|---------|
| **[RESUMEN_EJECUTIVO.md](RESUMEN_EJECUTIVO.md)** | Visión general del proyecto | ~12 |
| **[REQUISITOS_FUNCIONALES.md](REQUISITOS_FUNCIONALES.md)** | 56 requisitos funcionales detallados | ~12 |
| **[ARQUITECTURA.md](ARQUITECTURA.md)** | Diseño técnico y módulos | ~15 |
| **[BASE_DE_DATOS.md](BASE_DE_DATOS.md)** | Modelo de datos, SQL y consultas | ~18 |
| **[EJEMPLOS_IMPLEMENTACION.md](EJEMPLOS_IMPLEMENTACION.md)** | Código de ejemplo listo para usar | ~15 |
| **[create_database.sql](create_database.sql)** | Script SQL ejecutable | ~8 |

### 🎯 ¿Por Dónde Empezar?

1. **¿Eres gestor o product owner?** → Lee el [RESUMEN_EJECUTIVO.md](RESUMEN_EJECUTIVO.md)
2. **¿Eres analista?** → Lee [REQUISITOS_FUNCIONALES.md](REQUISITOS_FUNCIONALES.md)
3. **¿Eres arquitecto de software?** → Lee [ARQUITECTURA.md](ARQUITECTURA.md)
4. **¿Eres DBA o diseñas datos?** → Lee [BASE_DE_DATOS.md](BASE_DE_DATOS.md)
5. **¿Eres desarrollador?** → Lee [EJEMPLOS_IMPLEMENTACION.md](EJEMPLOS_IMPLEMENTACION.md)

---

## 🛠️ TECNOLOGÍAS

### Backend
- **Python 3.x** - Lenguaje de programación
- **Flask 3.0** - Framework web
- **SQLAlchemy 3.0** - ORM para base de datos
- **Flask-WTF** - Formularios y validación
- **ReportLab** - Generación de PDF

### Frontend
- **HTML5 + CSS3** - Estructura y estilos
- **Bootstrap 3** - Framework UI responsive
- **jQuery 3** - Manipulación DOM
- **DataTables** - Tablas interactivas
- **Select2** - Autocompletado avanzado
- **SmartAdmin Template** - Plantilla de administración

### Base de Datos
- **SQLite 3** - Base de datos embebida
- **15 Tablas** - Modelo normalizado 3FN
- **25+ Índices** - Optimización de consultas
- **8 Triggers** - Auditoría automática

---

## 🚀 INICIO RÁPIDO

### Prerrequisitos

```bash
- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git (opcional)
```

### Instalación

1. **Clonar o descargar el repositorio**

```bash
git clone https://github.com/tuusuario/erp-generico.git
cd erp-generico
```

2. **Crear entorno virtual**

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. **Instalar dependencias**

```bash
pip install -r requirements.txt
```

4. **Crear la base de datos**

```bash
# Opción 1: Con Flask-Migrate
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# Opción 2: Con el script SQL
sqlite3 instance/erp.db < create_database.sql
```

5. **Copiar plantilla SmartAdmin**

```bash
# Copiar los archivos de la carpeta web/ a app/static/
cp -r web/css app/static/
cp -r web/js app/static/
cp -r web/img app/static/
cp -r web/fonts app/static/
```

6. **Ejecutar la aplicación**

```bash
python run.py
```

7. **Abrir en el navegador**

```
http://localhost:5000
```

### Datos de Prueba

La base de datos se crea con datos de ejemplo:
- 2 Clientes
- 2 Proveedores
- 5 Productos (3 inventariables + 2 servicios)

---

## 📁 ESTRUCTURA DEL PROYECTO

```
erp_generico/
│
├── README.md                           # Este archivo
├── RESUMEN_EJECUTIVO.md               # Visión general del proyecto
├── REQUISITOS_FUNCIONALES.md          # Requisitos detallados
├── ARQUITECTURA.md                    # Diseño técnico
├── BASE_DE_DATOS.md                   # Modelo de datos
├── EJEMPLOS_IMPLEMENTACION.md         # Código de ejemplo
├── create_database.sql                # Script de creación de BD
│
├── requirements.txt                   # Dependencias Python
├── config.py                          # Configuración
├── run.py                             # Punto de entrada
│
├── instance/
│   └── erp.db                         # Base de datos SQLite
│
└── app/
    ├── __init__.py                    # Inicialización Flask
    │
    ├── models/                        # Modelos de datos (ORM)
    │   ├── __init__.py
    │   ├── cliente.py
    │   ├── proveedor.py
    │   ├── producto.py
    │   ├── oferta.py
    │   ├── pedido.py
    │   ├── albaran.py
    │   ├── factura.py
    │   └── movimiento_stock.py
    │
    ├── services/                      # Lógica de negocio
    │   ├── __init__.py
    │   ├── cliente_service.py
    │   ├── proveedor_service.py
    │   ├── producto_service.py
    │   ├── documento_service.py
    │   ├── stock_service.py
    │   ├── conversion_service.py
    │   └── pdf_service.py
    │
    ├── controllers/                   # Controladores (Blueprints)
    │   ├── __init__.py
    │   ├── main.py                    # Dashboard
    │   ├── clientes.py
    │   ├── proveedores.py
    │   ├── productos.py
    │   ├── ofertas.py
    │   ├── pedidos.py
    │   ├── albaranes.py
    │   └── facturas.py
    │
    ├── forms/                         # Formularios (WTForms)
    │   ├── __init__.py
    │   ├── cliente_form.py
    │   ├── proveedor_form.py
    │   ├── producto_form.py
    │   └── ...
    │
    ├── templates/                     # Plantillas HTML (Jinja2)
    │   ├── base.html
    │   ├── dashboard.html
    │   ├── clientes/
    │   ├── proveedores/
    │   ├── productos/
    │   ├── ofertas/
    │   ├── pedidos/
    │   ├── albaranes/
    │   └── facturas/
    │
    ├── static/                        # Archivos estáticos
    │   ├── css/                       # SmartAdmin CSS
    │   ├── js/                        # SmartAdmin JS
    │   ├── img/                       # Imágenes
    │   ├── fonts/                     # Fuentes
    │   └── custom/                    # CSS/JS personalizados
    │
    └── utils/                         # Utilidades
        ├── __init__.py
        ├── validators.py              # Validadores personalizados
        ├── helpers.py                 # Funciones auxiliares
        └── constants.py               # Constantes
```

---

## 📊 CAPTURAS DE PANTALLA

### Dashboard Principal
![Dashboard](docs/screenshots/dashboard.png)
*KPIs en tiempo real, gráficos de ventas, alertas de stock*

### Lista de Clientes
![Clientes](docs/screenshots/clientes.png)
*Tabla con búsqueda, filtros y paginación*

### Detalle de Factura
![Factura](docs/screenshots/factura.png)
*Vista completa con líneas de detalle y botón de exportar PDF*

### Flujo de Conversión
![Flujo](docs/screenshots/flujo.png)
*De oferta a factura en pocos clics*

> **Nota**: Las capturas se generarán tras la implementación

---

## 📈 ROADMAP

### Versión 1.0 (MVP) - ✅ Diseño Completo
- [x] Requisitos funcionales
- [x] Arquitectura del sistema
- [x] Diseño de base de datos
- [x] Ejemplos de código
- [ ] Implementación backend
- [ ] Implementación frontend
- [ ] Testing

### Versión 1.1 (Mejoras)
- [ ] Autenticación de usuarios
- [ ] Sistema de roles y permisos
- [ ] Multi-empresa
- [ ] Envío de emails
- [ ] Más reportes

### Versión 2.0 (Avanzado)
- [ ] API RESTful
- [ ] App móvil
- [ ] Business Intelligence
- [ ] Módulo de contabilidad
- [ ] Integración con servicios externos

---

## 🤝 CONTRIBUIR

Las contribuciones son bienvenidas! Si quieres contribuir:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

### Áreas donde puedes contribuir

- 🐛 Reportar bugs
- ✨ Proponer nuevas características
- 📝 Mejorar la documentación
- 🔧 Implementar módulos
- 🧪 Escribir tests
- 🎨 Mejorar la UI/UX
- 🌍 Traducir a otros idiomas

---

## 📝 LICENCIA

Este proyecto está bajo la Licencia MIT. Ver el archivo [LICENSE](LICENSE) para más detalles.

---

## 👥 AUTORES

- **Diseño y Documentación** - [Tu Nombre](https://github.com/tuusuario)

---

## 🙏 AGRADECIMIENTOS

- [SmartAdmin](https://wrapbootstrap.com/theme/smartadmin-responsive-webapp-WB0573SK0) - Plantilla de administración
- [Flask](https://flask.palletsprojects.com/) - Framework web
- [Bootstrap](https://getbootstrap.com/) - Framework CSS
- Comunidad de Python y Open Source

---

## 📞 SOPORTE

¿Tienes preguntas o problemas?

- 📧 Email: info@miempresa.com
- 💬 Issues: [GitHub Issues](https://github.com/tuusuario/erp-generico/issues)
- 📖 Wiki: [GitHub Wiki](https://github.com/tuusuario/erp-generico/wiki)

---

## 📊 ESTADÍSTICAS DEL PROYECTO

| Métrica | Valor |
|---------|-------|
| **Líneas de Documentación** | ~15,000 |
| **Requisitos Funcionales** | 56 |
| **Tablas en BD** | 15 |
| **Módulos** | 8 |
| **Plantillas HTML** | 30+ |
| **Tiempo de Desarrollo Estimado** | 12-16 semanas |

---

## 🔗 ENLACES ÚTILES

- [Documentación de Flask](https://flask.palletsprojects.com/)
- [Documentación de SQLAlchemy](https://docs.sqlalchemy.org/)
- [Documentación de Bootstrap](https://getbootstrap.com/docs/3.4/)
- [Documentación de jQuery](https://api.jquery.com/)
- [SmartAdmin Docs](https://smartadmin.lodev09.com/docs/)

---

<p align="center">
  <strong>Desarrollado con ❤️ para facilitar la gestión empresarial</strong>
</p>

<p align="center">
  <sub>Enero 2026 - Versión 1.0</sub>
</p>
