# DISEÑO DE BASE DE DATOS - ERP GENÉRICO

## 1. DIAGRAMA ENTIDAD-RELACIÓN

```
┌─────────────┐          ┌──────────────┐          ┌─────────────┐
│   CLIENTE   │          │  PROVEEDOR   │          │  PRODUCTO   │
├─────────────┤          ├──────────────┤          ├─────────────┤
│ id (PK)     │          │ id (PK)      │          │ id (PK)     │
│ nombre      │          │ nombre       │          │ codigo      │
│ cif_nif     │          │ cif_nif      │          │ nombre      │
│ direccion   │          │ direccion    │          │ descripcion │
│ telefono    │          │ telefono     │          │ tipo        │
│ email       │          │ email        │          │ precio      │
│ activo      │          │ activo       │          │ stock_actual│
│ fecha_alta  │          │ fecha_alta   │          │ stock_minimo│
└──────┬──────┘          └──────┬───────┘          └──────┬──────┘
       │                        │                         │
       │                        │                         │
       │ 1                      │ 1                       │ N
       │                        │                         │
       │ N                      │ N                       │ 1
       │                        │                         │
┌──────▼──────┐          ┌──────▼────────┐        ┌──────▼──────────┐
│   OFERTA    │          │ PEDIDO_COMPRA │        │ MOVIMIENTO_STOCK│
├─────────────┤          ├───────────────┤        ├─────────────────┤
│ id (PK)     │          │ id (PK)       │        │ id (PK)         │
│ numero      │          │ numero        │        │ producto_id (FK)│
│ cliente_id  │◄─┐       │ proveedor_id  │        │ tipo            │
│ fecha       │  │       │ fecha         │        │ cantidad        │
│ validez     │  │       │ fecha_entrega │        │ fecha           │
│ estado      │  │       │ estado        │        │ motivo          │
│ subtotal    │  │       │ subtotal      │        │ documento_tipo  │
│ iva         │  │       │ iva           │        │ documento_id    │
│ total       │  │       │ total         │        └─────────────────┘
└─────┬───────┘  │       └───────┬───────┘
      │          │               │
      │ 1        │               │ 1
      │          │               │
      │ N        │               │ N
      │          │               │
┌─────▼──────────┴──┐     ┌──────▼────────────┐
│  OFERTA_LINEA     │     │PEDIDO_COMPRA_LINEA│
├───────────────────┤     ├───────────────────┤
│ id (PK)           │     │ id (PK)           │
│ oferta_id (FK)    │     │ pedido_id (FK)    │
│ producto_id (FK)  │     │ producto_id (FK)  │
│ cantidad          │     │ cantidad          │
│ precio_unitario   │     │ precio_unitario   │
│ descuento         │     │ total             │
│ total             │     └───────────────────┘
└───────────────────┘

┌─────────────┐
│PEDIDO_VENTA │
├─────────────┤
│ id (PK)     │
│ numero      │
│ cliente_id  │────────┐
│ oferta_id   │───┐    │
│ fecha       │   │    │
│ fecha_entrega   │    │
│ estado      │   │    │
│ subtotal    │   │    │
│ iva         │   │    │
│ total       │   │    │
└──────┬──────┘   │    │
       │          │    │
       │ 1        │    │
       │          │    │
       │ N        │    │
       │          │    │
┌──────▼─────────────┐ │
│PEDIDO_VENTA_LINEA  │ │
├────────────────────┤ │
│ id (PK)            │ │
│ pedido_id (FK)     │ │
│ producto_id (FK)   │ │
│ cantidad           │ │
│ cantidad_servida   │ │
│ precio_unitario    │ │
│ descuento          │ │
│ total              │ │
└────────────────────┘ │
                       │
       ┌───────────────┘
       │
       │ 1
       │
       │ N
       │
┌──────▼──────┐
│   ALBARAN   │
├─────────────┤
│ id (PK)     │
│ numero      │
│ cliente_id  │──────────┐
│ pedido_id   │────┐     │
│ fecha       │    │     │
│ estado      │    │     │
│ subtotal    │    │     │
│ iva         │    │     │
│ total       │    │     │
└──────┬──────┘    │     │
       │           │     │
       │ 1         │     │
       │           │     │
       │ N         │     │
       │           │     │
┌──────▼────────┐  │     │
│ ALBARAN_LINEA │  │     │
├───────────────┤  │     │
│ id (PK)       │  │     │
│ albaran_id(FK)│  │     │
│ producto_id   │  │     │
│ cantidad      │  │     │
│ precio_unitario   │     │
│ descuento     │  │     │
│ total         │  │     │
└───────────────┘  │     │
                   │     │
       ┌───────────┘     │
       │                 │
       │ 1               │
       │                 │
       │ N               │
       │                 │
┌──────▼──────┐          │
│   FACTURA   │          │
├─────────────┤          │
│ id (PK)     │          │
│ numero      │          │
│ cliente_id  │◄─────────┘
│ fecha       │
│ fecha_vencimiento
│ estado      │
│ subtotal    │
│ iva         │
│ total       │
│ fecha_cobro │
│ metodo_cobro│
└──────┬──────┘
       │
       │ 1
       │
       │ N
       │
┌──────▼─────────┐
│ FACTURA_LINEA  │
├────────────────┤
│ id (PK)        │
│ factura_id (FK)│
│ producto_id    │
│ descripcion    │
│ cantidad       │
│ precio_unitario│
│ descuento      │
│ total          │
│ albaran_id (FK)│
└────────────────┘

┌────────────────────┐
│FACTURA_ALBARAN     │  (Tabla intermedia N:N)
├────────────────────┤
│ factura_id (FK,PK) │
│ albaran_id (FK,PK) │
└────────────────────┘
```

---

## 2. SCRIPT SQL DE CREACIÓN DE BASE DE DATOS

```sql
-- ============================================
-- TABLAS MAESTRAS
-- ============================================

-- Tabla: CLIENTES
CREATE TABLE clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre VARCHAR(200) NOT NULL,
    cif_nif VARCHAR(20) NOT NULL UNIQUE,
    direccion VARCHAR(255),
    codigo_postal VARCHAR(10),
    ciudad VARCHAR(100),
    pais VARCHAR(100) DEFAULT 'España',
    telefono VARCHAR(20),
    email VARCHAR(100) NOT NULL,
    activo BOOLEAN DEFAULT 1,
    fecha_alta DATETIME DEFAULT CURRENT_TIMESTAMP,
    fecha_modificacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    notas TEXT
);

CREATE INDEX idx_clientes_cif ON clientes(cif_nif);
CREATE INDEX idx_clientes_nombre ON clientes(nombre);

-- Tabla: PROVEEDORES
CREATE TABLE proveedores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre VARCHAR(200) NOT NULL,
    cif_nif VARCHAR(20) NOT NULL UNIQUE,
    direccion VARCHAR(255),
    codigo_postal VARCHAR(10),
    ciudad VARCHAR(100),
    pais VARCHAR(100) DEFAULT 'España',
    telefono VARCHAR(20),
    email VARCHAR(100) NOT NULL,
    activo BOOLEAN DEFAULT 1,
    fecha_alta DATETIME DEFAULT CURRENT_TIMESTAMP,
    fecha_modificacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    notas TEXT
);

CREATE INDEX idx_proveedores_cif ON proveedores(cif_nif);
CREATE INDEX idx_proveedores_nombre ON proveedores(nombre);

-- Tabla: PRODUCTOS
CREATE TABLE productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo VARCHAR(50) NOT NULL UNIQUE,
    nombre VARCHAR(200) NOT NULL,
    descripcion TEXT,
    tipo VARCHAR(20) NOT NULL CHECK(tipo IN ('inventariable', 'servicio')),
    precio DECIMAL(10, 2) NOT NULL CHECK(precio >= 0),
    stock_actual INTEGER DEFAULT 0,
    stock_minimo INTEGER DEFAULT 0,
    activo BOOLEAN DEFAULT 1,
    fecha_alta DATETIME DEFAULT CURRENT_TIMESTAMP,
    fecha_modificacion DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_productos_codigo ON productos(codigo);
CREATE INDEX idx_productos_nombre ON productos(nombre);
CREATE INDEX idx_productos_tipo ON productos(tipo);

-- ============================================
-- TABLAS DE DOCUMENTOS COMERCIALES
-- ============================================

-- Tabla: OFERTAS
CREATE TABLE ofertas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    numero VARCHAR(50) NOT NULL UNIQUE,
    cliente_id INTEGER NOT NULL,
    fecha DATE NOT NULL,
    validez_dias INTEGER DEFAULT 15,
    fecha_validez DATE NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'borrador' 
        CHECK(estado IN ('borrador', 'enviada', 'aceptada', 'rechazada', 'convertida')),
    subtotal DECIMAL(10, 2) DEFAULT 0,
    iva_porcentaje DECIMAL(5, 2) DEFAULT 21.00,
    iva_importe DECIMAL(10, 2) DEFAULT 0,
    total DECIMAL(10, 2) DEFAULT 0,
    observaciones TEXT,
    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    fecha_modificacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id)
);

CREATE INDEX idx_ofertas_cliente ON ofertas(cliente_id);
CREATE INDEX idx_ofertas_fecha ON ofertas(fecha);
CREATE INDEX idx_ofertas_estado ON ofertas(estado);

-- Tabla: OFERTAS_LINEAS
CREATE TABLE ofertas_lineas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    oferta_id INTEGER NOT NULL,
    producto_id INTEGER NOT NULL,
    descripcion TEXT,
    cantidad DECIMAL(10, 2) NOT NULL CHECK(cantidad > 0),
    precio_unitario DECIMAL(10, 2) NOT NULL CHECK(precio_unitario >= 0),
    descuento_porcentaje DECIMAL(5, 2) DEFAULT 0 CHECK(descuento_porcentaje >= 0 AND descuento_porcentaje <= 100),
    total DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (oferta_id) REFERENCES ofertas(id) ON DELETE CASCADE,
    FOREIGN KEY (producto_id) REFERENCES productos(id)
);

CREATE INDEX idx_ofertas_lineas_oferta ON ofertas_lineas(oferta_id);
CREATE INDEX idx_ofertas_lineas_producto ON ofertas_lineas(producto_id);

-- Tabla: PEDIDOS_VENTA
CREATE TABLE pedidos_venta (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    numero VARCHAR(50) NOT NULL UNIQUE,
    cliente_id INTEGER NOT NULL,
    oferta_id INTEGER,
    fecha DATE NOT NULL,
    fecha_entrega DATE,
    estado VARCHAR(20) NOT NULL DEFAULT 'pendiente'
        CHECK(estado IN ('pendiente', 'parcialmente_servido', 'servido', 'cancelado')),
    subtotal DECIMAL(10, 2) DEFAULT 0,
    iva_porcentaje DECIMAL(5, 2) DEFAULT 21.00,
    iva_importe DECIMAL(10, 2) DEFAULT 0,
    total DECIMAL(10, 2) DEFAULT 0,
    observaciones TEXT,
    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    fecha_modificacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id),
    FOREIGN KEY (oferta_id) REFERENCES ofertas(id)
);

CREATE INDEX idx_pedidos_venta_cliente ON pedidos_venta(cliente_id);
CREATE INDEX idx_pedidos_venta_fecha ON pedidos_venta(fecha);
CREATE INDEX idx_pedidos_venta_estado ON pedidos_venta(estado);

-- Tabla: PEDIDOS_VENTA_LINEAS
CREATE TABLE pedidos_venta_lineas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pedido_id INTEGER NOT NULL,
    producto_id INTEGER NOT NULL,
    descripcion TEXT,
    cantidad DECIMAL(10, 2) NOT NULL CHECK(cantidad > 0),
    cantidad_servida DECIMAL(10, 2) DEFAULT 0,
    precio_unitario DECIMAL(10, 2) NOT NULL CHECK(precio_unitario >= 0),
    descuento_porcentaje DECIMAL(5, 2) DEFAULT 0 CHECK(descuento_porcentaje >= 0 AND descuento_porcentaje <= 100),
    total DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (pedido_id) REFERENCES pedidos_venta(id) ON DELETE CASCADE,
    FOREIGN KEY (producto_id) REFERENCES productos(id)
);

CREATE INDEX idx_pedidos_venta_lineas_pedido ON pedidos_venta_lineas(pedido_id);
CREATE INDEX idx_pedidos_venta_lineas_producto ON pedidos_venta_lineas(producto_id);

-- Tabla: PEDIDOS_COMPRA
CREATE TABLE pedidos_compra (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    numero VARCHAR(50) NOT NULL UNIQUE,
    proveedor_id INTEGER NOT NULL,
    fecha DATE NOT NULL,
    fecha_entrega DATE,
    estado VARCHAR(20) NOT NULL DEFAULT 'pendiente'
        CHECK(estado IN ('pendiente', 'parcialmente_recibido', 'recibido', 'cancelado')),
    subtotal DECIMAL(10, 2) DEFAULT 0,
    iva_porcentaje DECIMAL(5, 2) DEFAULT 21.00,
    iva_importe DECIMAL(10, 2) DEFAULT 0,
    total DECIMAL(10, 2) DEFAULT 0,
    observaciones TEXT,
    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    fecha_modificacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (proveedor_id) REFERENCES proveedores(id)
);

CREATE INDEX idx_pedidos_compra_proveedor ON pedidos_compra(proveedor_id);
CREATE INDEX idx_pedidos_compra_fecha ON pedidos_compra(fecha);
CREATE INDEX idx_pedidos_compra_estado ON pedidos_compra(estado);

-- Tabla: PEDIDOS_COMPRA_LINEAS
CREATE TABLE pedidos_compra_lineas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pedido_id INTEGER NOT NULL,
    producto_id INTEGER NOT NULL,
    descripcion TEXT,
    cantidad DECIMAL(10, 2) NOT NULL CHECK(cantidad > 0),
    cantidad_recibida DECIMAL(10, 2) DEFAULT 0,
    precio_unitario DECIMAL(10, 2) NOT NULL CHECK(precio_unitario >= 0),
    total DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (pedido_id) REFERENCES pedidos_compra(id) ON DELETE CASCADE,
    FOREIGN KEY (producto_id) REFERENCES productos(id)
);

CREATE INDEX idx_pedidos_compra_lineas_pedido ON pedidos_compra_lineas(pedido_id);
CREATE INDEX idx_pedidos_compra_lineas_producto ON pedidos_compra_lineas(producto_id);

-- Tabla: ALBARANES
CREATE TABLE albaranes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    numero VARCHAR(50) NOT NULL UNIQUE,
    cliente_id INTEGER NOT NULL,
    pedido_id INTEGER,
    fecha DATE NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'borrador'
        CHECK(estado IN ('borrador', 'confirmado', 'facturado')),
    subtotal DECIMAL(10, 2) DEFAULT 0,
    iva_porcentaje DECIMAL(5, 2) DEFAULT 21.00,
    iva_importe DECIMAL(10, 2) DEFAULT 0,
    total DECIMAL(10, 2) DEFAULT 0,
    observaciones TEXT,
    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    fecha_modificacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id),
    FOREIGN KEY (pedido_id) REFERENCES pedidos_venta(id)
);

CREATE INDEX idx_albaranes_cliente ON albaranes(cliente_id);
CREATE INDEX idx_albaranes_pedido ON albaranes(pedido_id);
CREATE INDEX idx_albaranes_fecha ON albaranes(fecha);
CREATE INDEX idx_albaranes_estado ON albaranes(estado);

-- Tabla: ALBARANES_LINEAS
CREATE TABLE albaranes_lineas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    albaran_id INTEGER NOT NULL,
    producto_id INTEGER NOT NULL,
    descripcion TEXT,
    cantidad DECIMAL(10, 2) NOT NULL CHECK(cantidad > 0),
    precio_unitario DECIMAL(10, 2) NOT NULL CHECK(precio_unitario >= 0),
    descuento_porcentaje DECIMAL(5, 2) DEFAULT 0 CHECK(descuento_porcentaje >= 0 AND descuento_porcentaje <= 100),
    total DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (albaran_id) REFERENCES albaranes(id) ON DELETE CASCADE,
    FOREIGN KEY (producto_id) REFERENCES productos(id)
);

CREATE INDEX idx_albaranes_lineas_albaran ON albaranes_lineas(albaran_id);
CREATE INDEX idx_albaranes_lineas_producto ON albaranes_lineas(producto_id);

-- Tabla: FACTURAS
CREATE TABLE facturas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    numero VARCHAR(50) NOT NULL UNIQUE,
    serie VARCHAR(10) DEFAULT 'A',
    ejercicio INTEGER NOT NULL,
    numero_factura INTEGER NOT NULL,
    cliente_id INTEGER NOT NULL,
    fecha DATE NOT NULL,
    fecha_vencimiento DATE,
    estado VARCHAR(20) NOT NULL DEFAULT 'borrador'
        CHECK(estado IN ('borrador', 'emitida', 'cobrada', 'anulada')),
    subtotal DECIMAL(10, 2) DEFAULT 0,
    iva_porcentaje DECIMAL(5, 2) DEFAULT 21.00,
    iva_importe DECIMAL(10, 2) DEFAULT 0,
    total DECIMAL(10, 2) DEFAULT 0,
    fecha_cobro DATE,
    metodo_cobro VARCHAR(50),
    observaciones TEXT,
    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    fecha_modificacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id),
    UNIQUE(serie, ejercicio, numero_factura)
);

CREATE INDEX idx_facturas_cliente ON facturas(cliente_id);
CREATE INDEX idx_facturas_fecha ON facturas(fecha);
CREATE INDEX idx_facturas_estado ON facturas(estado);
CREATE INDEX idx_facturas_numero ON facturas(numero);

-- Tabla: FACTURAS_LINEAS
CREATE TABLE facturas_lineas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    factura_id INTEGER NOT NULL,
    producto_id INTEGER,
    descripcion TEXT NOT NULL,
    cantidad DECIMAL(10, 2) NOT NULL CHECK(cantidad > 0),
    precio_unitario DECIMAL(10, 2) NOT NULL CHECK(precio_unitario >= 0),
    descuento_porcentaje DECIMAL(5, 2) DEFAULT 0 CHECK(descuento_porcentaje >= 0 AND descuento_porcentaje <= 100),
    total DECIMAL(10, 2) NOT NULL,
    albaran_id INTEGER,
    FOREIGN KEY (factura_id) REFERENCES facturas(id) ON DELETE CASCADE,
    FOREIGN KEY (producto_id) REFERENCES productos(id),
    FOREIGN KEY (albaran_id) REFERENCES albaranes(id)
);

CREATE INDEX idx_facturas_lineas_factura ON facturas_lineas(factura_id);
CREATE INDEX idx_facturas_lineas_producto ON facturas_lineas(producto_id);
CREATE INDEX idx_facturas_lineas_albaran ON facturas_lineas(albaran_id);

-- Tabla: FACTURAS_ALBARANES (Relación N:N)
CREATE TABLE facturas_albaranes (
    factura_id INTEGER NOT NULL,
    albaran_id INTEGER NOT NULL,
    PRIMARY KEY (factura_id, albaran_id),
    FOREIGN KEY (factura_id) REFERENCES facturas(id) ON DELETE CASCADE,
    FOREIGN KEY (albaran_id) REFERENCES albaranes(id) ON DELETE CASCADE
);

CREATE INDEX idx_facturas_albaranes_factura ON facturas_albaranes(factura_id);
CREATE INDEX idx_facturas_albaranes_albaran ON facturas_albaranes(albaran_id);

-- ============================================
-- TABLA DE MOVIMIENTOS DE STOCK
-- ============================================

CREATE TABLE movimientos_stock (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    producto_id INTEGER NOT NULL,
    tipo VARCHAR(20) NOT NULL CHECK(tipo IN ('entrada', 'salida', 'ajuste')),
    cantidad DECIMAL(10, 2) NOT NULL,
    stock_anterior DECIMAL(10, 2) NOT NULL,
    stock_nuevo DECIMAL(10, 2) NOT NULL,
    fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
    motivo VARCHAR(100),
    documento_tipo VARCHAR(50),
    documento_id INTEGER,
    observaciones TEXT,
    FOREIGN KEY (producto_id) REFERENCES productos(id)
);

CREATE INDEX idx_movimientos_stock_producto ON movimientos_stock(producto_id);
CREATE INDEX idx_movimientos_stock_fecha ON movimientos_stock(fecha);
CREATE INDEX idx_movimientos_stock_tipo ON movimientos_stock(tipo);

-- ============================================
-- TRIGGERS PARA ACTUALIZAR FECHA_MODIFICACION
-- ============================================

-- Trigger para clientes
CREATE TRIGGER update_clientes_timestamp 
AFTER UPDATE ON clientes
BEGIN
    UPDATE clientes SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para proveedores
CREATE TRIGGER update_proveedores_timestamp 
AFTER UPDATE ON proveedores
BEGIN
    UPDATE proveedores SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para productos
CREATE TRIGGER update_productos_timestamp 
AFTER UPDATE ON productos
BEGIN
    UPDATE productos SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para ofertas
CREATE TRIGGER update_ofertas_timestamp 
AFTER UPDATE ON ofertas
BEGIN
    UPDATE ofertas SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para pedidos_venta
CREATE TRIGGER update_pedidos_venta_timestamp 
AFTER UPDATE ON pedidos_venta
BEGIN
    UPDATE pedidos_venta SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para pedidos_compra
CREATE TRIGGER update_pedidos_compra_timestamp 
AFTER UPDATE ON pedidos_compra
BEGIN
    UPDATE pedidos_compra SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para albaranes
CREATE TRIGGER update_albaranes_timestamp 
AFTER UPDATE ON albaranes
BEGIN
    UPDATE albaranes SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para facturas
CREATE TRIGGER update_facturas_timestamp 
AFTER UPDATE ON facturas
BEGIN
    UPDATE facturas SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- ============================================
-- DATOS INICIALES DE EJEMPLO
-- ============================================

-- Insertar cliente de ejemplo
INSERT INTO clientes (nombre, cif_nif, direccion, codigo_postal, ciudad, telefono, email)
VALUES ('Cliente Ejemplo S.L.', 'B12345678', 'Calle Mayor 1', '28001', 'Madrid', '912345678', 'cliente@ejemplo.com');

-- Insertar proveedor de ejemplo
INSERT INTO proveedores (nombre, cif_nif, direccion, codigo_postal, ciudad, telefono, email)
VALUES ('Proveedor Ejemplo S.A.', 'A87654321', 'Avenida Principal 10', '08001', 'Barcelona', '934567890', 'proveedor@ejemplo.com');

-- Insertar productos de ejemplo
INSERT INTO productos (codigo, nombre, descripcion, tipo, precio, stock_actual, stock_minimo)
VALUES 
    ('PROD001', 'Producto Inventariable 1', 'Descripción del producto 1', 'inventariable', 25.00, 100, 10),
    ('PROD002', 'Producto Inventariable 2', 'Descripción del producto 2', 'inventariable', 45.50, 50, 5),
    ('SERV001', 'Servicio de Consultoría', 'Servicio de consultoría profesional', 'servicio', 75.00, 0, 0);
```

---

## 3. CONSULTAS SQL ÚTILES

### 3.1 Consultas de Negocio

```sql
-- Obtener todos los clientes activos con sus datos de contacto
SELECT id, nombre, cif_nif, telefono, email, ciudad
FROM clientes
WHERE activo = 1
ORDER BY nombre;

-- Productos con stock por debajo del mínimo
SELECT codigo, nombre, stock_actual, stock_minimo, (stock_minimo - stock_actual) as faltante
FROM productos
WHERE tipo = 'inventariable' 
  AND stock_actual < stock_minimo
  AND activo = 1
ORDER BY faltante DESC;

-- Ofertas pendientes de aceptación o envío
SELECT o.numero, c.nombre as cliente, o.fecha, o.fecha_validez, o.total, o.estado
FROM ofertas o
JOIN clientes c ON o.cliente_id = c.id
WHERE o.estado IN ('borrador', 'enviada')
  AND o.fecha_validez >= DATE('now')
ORDER BY o.fecha DESC;

-- Pedidos de venta pendientes de servir
SELECT pv.numero, c.nombre as cliente, pv.fecha, pv.fecha_entrega, pv.total, pv.estado
FROM pedidos_venta pv
JOIN clientes c ON pv.cliente_id = c.id
WHERE pv.estado IN ('pendiente', 'parcialmente_servido')
ORDER BY pv.fecha_entrega;

-- Albaranes confirmados pero no facturados
SELECT a.numero, c.nombre as cliente, a.fecha, a.total
FROM albaranes a
JOIN clientes c ON a.cliente_id = c.id
WHERE a.estado = 'confirmado'
ORDER BY a.fecha;

-- Facturas pendientes de cobro
SELECT f.numero, c.nombre as cliente, f.fecha, f.fecha_vencimiento, f.total, 
       JULIANDAY(DATE('now')) - JULIANDAY(f.fecha_vencimiento) as dias_vencidos
FROM facturas f
JOIN clientes c ON f.cliente_id = c.id
WHERE f.estado = 'emitida'
ORDER BY f.fecha_vencimiento;

-- Historial de movimientos de stock de un producto
SELECT ms.fecha, ms.tipo, ms.cantidad, ms.stock_anterior, ms.stock_nuevo, 
       ms.motivo, ms.documento_tipo, ms.documento_id
FROM movimientos_stock ms
WHERE ms.producto_id = 1
ORDER BY ms.fecha DESC;

-- Total de ventas por cliente en un período
SELECT c.nombre, COUNT(f.id) as num_facturas, SUM(f.total) as total_ventas
FROM clientes c
LEFT JOIN facturas f ON c.id = f.cliente_id
WHERE f.fecha BETWEEN '2024-01-01' AND '2024-12-31'
  AND f.estado != 'anulada'
GROUP BY c.id, c.nombre
ORDER BY total_ventas DESC;

-- Productos más vendidos
SELECT p.codigo, p.nombre, SUM(fl.cantidad) as cantidad_total, SUM(fl.total) as importe_total
FROM productos p
JOIN facturas_lineas fl ON p.id = fl.producto_id
JOIN facturas f ON fl.factura_id = f.id
WHERE f.fecha >= DATE('now', '-12 months')
  AND f.estado != 'anulada'
GROUP BY p.id, p.codigo, p.nombre
ORDER BY cantidad_total DESC
LIMIT 10;

-- Conversión de ofertas en pedidos (ratio de éxito)
SELECT 
    COUNT(CASE WHEN estado = 'aceptada' OR estado = 'convertida' THEN 1 END) as aceptadas,
    COUNT(CASE WHEN estado = 'rechazada' THEN 1 END) as rechazadas,
    COUNT(*) as total,
    ROUND(COUNT(CASE WHEN estado = 'aceptada' OR estado = 'convertida' THEN 1 END) * 100.0 / COUNT(*), 2) as porcentaje_exito
FROM ofertas
WHERE fecha >= DATE('now', '-12 months');
```

### 3.2 Consultas para Dashboard

```sql
-- KPIs del dashboard
-- Total de ventas del mes actual
SELECT SUM(total) as ventas_mes
FROM facturas
WHERE strftime('%Y-%m', fecha) = strftime('%Y-%m', 'now')
  AND estado != 'anulada';

-- Número de pedidos pendientes
SELECT COUNT(*) as pedidos_pendientes
FROM pedidos_venta
WHERE estado IN ('pendiente', 'parcialmente_servido');

-- Número de facturas pendientes de cobro
SELECT COUNT(*) as facturas_pendientes, SUM(total) as importe_pendiente
FROM facturas
WHERE estado = 'emitida';

-- Productos con stock crítico
SELECT COUNT(*) as productos_stock_bajo
FROM productos
WHERE tipo = 'inventariable'
  AND stock_actual < stock_minimo
  AND activo = 1;

-- Ventas por mes (últimos 12 meses) para gráfico
SELECT strftime('%Y-%m', fecha) as mes, SUM(total) as total_ventas
FROM facturas
WHERE fecha >= DATE('now', '-12 months')
  AND estado != 'anulada'
GROUP BY strftime('%Y-%m', fecha)
ORDER BY mes;
```

### 3.3 Consultas de Trazabilidad

```sql
-- Trazabilidad completa: Oferta → Pedido → Albarán → Factura
SELECT 
    o.numero as oferta,
    pv.numero as pedido,
    a.numero as albaran,
    f.numero as factura,
    c.nombre as cliente,
    o.fecha as fecha_oferta,
    pv.fecha as fecha_pedido,
    a.fecha as fecha_albaran,
    f.fecha as fecha_factura,
    f.total as importe_final
FROM ofertas o
LEFT JOIN pedidos_venta pv ON pv.oferta_id = o.id
LEFT JOIN albaranes a ON a.pedido_id = pv.id
LEFT JOIN facturas_albaranes fa ON fa.albaran_id = a.id
LEFT JOIN facturas f ON f.id = fa.factura_id
JOIN clientes c ON o.cliente_id = c.id
WHERE o.id = 1;

-- Ver líneas de detalle de una factura con origen (albarán/pedido)
SELECT 
    fl.descripcion,
    fl.cantidad,
    fl.precio_unitario,
    fl.descuento_porcentaje,
    fl.total,
    a.numero as albaran_origen,
    a.fecha as fecha_albaran
FROM facturas_lineas fl
LEFT JOIN albaranes a ON fl.albaran_id = a.id
WHERE fl.factura_id = 1
ORDER BY fl.id;
```

---

## 4. RELACIONES Y CARDINALIDADES

### 4.1 Relaciones Principales

| Relación | Tipo | Descripción |
|----------|------|-------------|
| Cliente → Ofertas | 1:N | Un cliente puede tener múltiples ofertas |
| Cliente → Pedidos Venta | 1:N | Un cliente puede tener múltiples pedidos |
| Cliente → Albaranes | 1:N | Un cliente puede tener múltiples albaranes |
| Cliente → Facturas | 1:N | Un cliente puede tener múltiples facturas |
| Proveedor → Pedidos Compra | 1:N | Un proveedor puede tener múltiples pedidos |
| Producto → Líneas Documentos | 1:N | Un producto puede estar en múltiples líneas |
| Producto → Movimientos Stock | 1:N | Un producto tiene múltiples movimientos |
| Oferta → Pedido Venta | 1:1 | Una oferta puede convertirse en un pedido |
| Pedido Venta → Albaranes | 1:N | Un pedido puede generar múltiples albaranes (entregas parciales) |
| Albarán → Factura | N:N | Varios albaranes pueden agruparse en una factura |
| Documento → Líneas | 1:N | Un documento tiene múltiples líneas de detalle |

### 4.2 Índices Aplicados

Índices creados para optimizar consultas frecuentes:
- Búsquedas por CIF/NIF en clientes y proveedores
- Búsquedas por código y nombre en productos
- Filtros por fecha en todos los documentos
- Filtros por estado en documentos
- Relaciones FK para joins eficientes

---

## 5. CONSIDERACIONES DE DISEÑO

### 5.1 Decisiones de Diseño

1. **Campos de Auditoría**: 
   - `fecha_creacion` y `fecha_modificacion` en todas las tablas principales
   - Triggers automáticos para actualizar `fecha_modificacion`

2. **Numeración de Documentos**:
   - Campo `numero` único para identificación visual
   - Para facturas: serie + ejercicio + número para control legal

3. **Líneas de Documentos**:
   - Tablas separadas para líneas de detalle
   - Relación 1:N con DELETE CASCADE
   - Guardado de precio y descuento al momento de la creación (histórico)

4. **Stock**:
   - Campo `stock_actual` en productos para consulta rápida
   - Tabla `movimientos_stock` para trazabilidad completa
   - Referencia a documento origen de movimiento

5. **Trazabilidad**:
   - FKs opcionales para mantener relación entre documentos convertidos
   - Tabla intermedia `facturas_albaranes` para relación N:N

6. **Flexibilidad**:
   - Campos `observaciones` en documentos
   - Campo `descripcion` en líneas (puede diferir del nombre del producto)
   - Productos pueden ser null en líneas de factura (para conceptos especiales)

---

## 6. NORMALIZACIÓN

La base de datos está normalizada en **3FN (Tercera Forma Normal)**:

- **1FN**: Todos los atributos son atómicos
- **2FN**: No hay dependencias parciales
- **3FN**: No hay dependencias transitivas

**Desnormalizaciones intencionales**:
- `stock_actual` en productos (se podría calcular desde movimientos)
- `cantidad_servida` en líneas de pedido (se podría calcular desde albaranes)
- Importes calculados (`subtotal`, `iva_importe`, `total`) para performance

---

## RESUMEN

✅ **15 Tablas principales**  
✅ **8 Triggers para auditoría**  
✅ **25+ Índices para optimización**  
✅ **Integridad referencial completa**  
✅ **Trazabilidad de documentos**  
✅ **Control de stock**  
✅ **Datos de ejemplo incluidos**  
