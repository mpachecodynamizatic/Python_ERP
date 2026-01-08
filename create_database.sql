-- ============================================
-- BASE DE DATOS ERP GENÉRICO
-- Versión: 1.0
-- Motor: SQLite 3
-- Fecha: 2026-01-05
-- ============================================

-- Desactivar foreign keys temporalmente para creación
PRAGMA foreign_keys = OFF;

-- ============================================
-- LIMPIEZA (Solo si se quiere recrear)
-- ============================================

-- DROP TABLE IF EXISTS movimientos_stock;
-- DROP TABLE IF EXISTS facturas_albaranes;
-- DROP TABLE IF EXISTS facturas_lineas;
-- DROP TABLE IF EXISTS facturas;
-- DROP TABLE IF EXISTS albaranes_lineas;
-- DROP TABLE IF EXISTS albaranes;
-- DROP TABLE IF EXISTS pedidos_compra_lineas;
-- DROP TABLE IF EXISTS pedidos_compra;
-- DROP TABLE IF EXISTS pedidos_venta_lineas;
-- DROP TABLE IF EXISTS pedidos_venta;
-- DROP TABLE IF EXISTS ofertas_lineas;
-- DROP TABLE IF EXISTS ofertas;
-- DROP TABLE IF EXISTS productos;
-- DROP TABLE IF EXISTS proveedores;
-- DROP TABLE IF EXISTS clientes;

-- ============================================
-- TABLAS MAESTRAS
-- ============================================

-- Tabla: CLIENTES
CREATE TABLE IF NOT EXISTS clientes (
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

CREATE INDEX IF NOT EXISTS idx_clientes_cif ON clientes(cif_nif);
CREATE INDEX IF NOT EXISTS idx_clientes_nombre ON clientes(nombre);

-- Tabla: PROVEEDORES
CREATE TABLE IF NOT EXISTS proveedores (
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

CREATE INDEX IF NOT EXISTS idx_proveedores_cif ON proveedores(cif_nif);
CREATE INDEX IF NOT EXISTS idx_proveedores_nombre ON proveedores(nombre);

-- Tabla: PRODUCTOS
CREATE TABLE IF NOT EXISTS productos (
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

CREATE INDEX IF NOT EXISTS idx_productos_codigo ON productos(codigo);
CREATE INDEX IF NOT EXISTS idx_productos_nombre ON productos(nombre);
CREATE INDEX IF NOT EXISTS idx_productos_tipo ON productos(tipo);

-- ============================================
-- TABLAS DE DOCUMENTOS COMERCIALES
-- ============================================

-- Tabla: OFERTAS
CREATE TABLE IF NOT EXISTS ofertas (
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

CREATE INDEX IF NOT EXISTS idx_ofertas_cliente ON ofertas(cliente_id);
CREATE INDEX IF NOT EXISTS idx_ofertas_fecha ON ofertas(fecha);
CREATE INDEX IF NOT EXISTS idx_ofertas_estado ON ofertas(estado);

-- Tabla: OFERTAS_LINEAS
CREATE TABLE IF NOT EXISTS ofertas_lineas (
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

CREATE INDEX IF NOT EXISTS idx_ofertas_lineas_oferta ON ofertas_lineas(oferta_id);
CREATE INDEX IF NOT EXISTS idx_ofertas_lineas_producto ON ofertas_lineas(producto_id);

-- Tabla: PEDIDOS_VENTA
CREATE TABLE IF NOT EXISTS pedidos_venta (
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

CREATE INDEX IF NOT EXISTS idx_pedidos_venta_cliente ON pedidos_venta(cliente_id);
CREATE INDEX IF NOT EXISTS idx_pedidos_venta_fecha ON pedidos_venta(fecha);
CREATE INDEX IF NOT EXISTS idx_pedidos_venta_estado ON pedidos_venta(estado);

-- Tabla: PEDIDOS_VENTA_LINEAS
CREATE TABLE IF NOT EXISTS pedidos_venta_lineas (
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

CREATE INDEX IF NOT EXISTS idx_pedidos_venta_lineas_pedido ON pedidos_venta_lineas(pedido_id);
CREATE INDEX IF NOT EXISTS idx_pedidos_venta_lineas_producto ON pedidos_venta_lineas(producto_id);

-- Tabla: PEDIDOS_COMPRA
CREATE TABLE IF NOT EXISTS pedidos_compra (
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

CREATE INDEX IF NOT EXISTS idx_pedidos_compra_proveedor ON pedidos_compra(proveedor_id);
CREATE INDEX IF NOT EXISTS idx_pedidos_compra_fecha ON pedidos_compra(fecha);
CREATE INDEX IF NOT EXISTS idx_pedidos_compra_estado ON pedidos_compra(estado);

-- Tabla: PEDIDOS_COMPRA_LINEAS
CREATE TABLE IF NOT EXISTS pedidos_compra_lineas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pedido_id INTEGER NOT NULL,
    producto_id INTEGER NOT NULL,
    descripcion TEXT,
    cantidad DECIMAL(10, 2) NOT NULL CHECK(cantidad > 0),
    cantidad_recibida DECIMAL(10, 2) DEFAULT 0,
    precio_unitario DECIMAL(10, 2) NOT NULL CHECK(precio_unitario >= 0),
    total DECIMAL(10, 2) DEFAULT 0,
    FOREIGN KEY (pedido_id) REFERENCES pedidos_compra(id) ON DELETE CASCADE,
    FOREIGN KEY (producto_id) REFERENCES productos(id)
);

CREATE INDEX IF NOT EXISTS idx_pedidos_compra_lineas_pedido ON pedidos_compra_lineas(pedido_id);
CREATE INDEX IF NOT EXISTS idx_pedidos_compra_lineas_producto ON pedidos_compra_lineas(producto_id);

-- Tabla: ALBARANES
CREATE TABLE IF NOT EXISTS albaranes (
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

CREATE INDEX IF NOT EXISTS idx_albaranes_cliente ON albaranes(cliente_id);
CREATE INDEX IF NOT EXISTS idx_albaranes_pedido ON albaranes(pedido_id);
CREATE INDEX IF NOT EXISTS idx_albaranes_fecha ON albaranes(fecha);
CREATE INDEX IF NOT EXISTS idx_albaranes_estado ON albaranes(estado);

-- Tabla: ALBARANES_LINEAS
CREATE TABLE IF NOT EXISTS albaranes_lineas (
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

CREATE INDEX IF NOT EXISTS idx_albaranes_lineas_albaran ON albaranes_lineas(albaran_id);
CREATE INDEX IF NOT EXISTS idx_albaranes_lineas_producto ON albaranes_lineas(producto_id);

-- Tabla: FACTURAS
CREATE TABLE IF NOT EXISTS facturas (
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

CREATE INDEX IF NOT EXISTS idx_facturas_cliente ON facturas(cliente_id);
CREATE INDEX IF NOT EXISTS idx_facturas_fecha ON facturas(fecha);
CREATE INDEX IF NOT EXISTS idx_facturas_estado ON facturas(estado);
CREATE INDEX IF NOT EXISTS idx_facturas_numero ON facturas(numero);

-- Tabla: FACTURAS_LINEAS
CREATE TABLE IF NOT EXISTS facturas_lineas (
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

CREATE INDEX IF NOT EXISTS idx_facturas_lineas_factura ON facturas_lineas(factura_id);
CREATE INDEX IF NOT EXISTS idx_facturas_lineas_producto ON facturas_lineas(producto_id);
CREATE INDEX IF NOT EXISTS idx_facturas_lineas_albaran ON facturas_lineas(albaran_id);

-- Tabla: FACTURAS_ALBARANES (Relación N:N)
CREATE TABLE IF NOT EXISTS facturas_albaranes (
    factura_id INTEGER NOT NULL,
    albaran_id INTEGER NOT NULL,
    PRIMARY KEY (factura_id, albaran_id),
    FOREIGN KEY (factura_id) REFERENCES facturas(id) ON DELETE CASCADE,
    FOREIGN KEY (albaran_id) REFERENCES albaranes(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_facturas_albaranes_factura ON facturas_albaranes(factura_id);
CREATE INDEX IF NOT EXISTS idx_facturas_albaranes_albaran ON facturas_albaranes(albaran_id);

-- ============================================
-- TABLA DE MOVIMIENTOS DE STOCK
-- ============================================

CREATE TABLE IF NOT EXISTS movimientos_stock (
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

CREATE INDEX IF NOT EXISTS idx_movimientos_stock_producto ON movimientos_stock(producto_id);
CREATE INDEX IF NOT EXISTS idx_movimientos_stock_fecha ON movimientos_stock(fecha);
CREATE INDEX IF NOT EXISTS idx_movimientos_stock_tipo ON movimientos_stock(tipo);

-- ============================================
-- TRIGGERS PARA ACTUALIZAR FECHA_MODIFICACION
-- ============================================

-- Trigger para clientes
DROP TRIGGER IF EXISTS update_clientes_timestamp;
CREATE TRIGGER update_clientes_timestamp 
AFTER UPDATE ON clientes
BEGIN
    UPDATE clientes SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para proveedores
DROP TRIGGER IF EXISTS update_proveedores_timestamp;
CREATE TRIGGER update_proveedores_timestamp 
AFTER UPDATE ON proveedores
BEGIN
    UPDATE proveedores SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para productos
DROP TRIGGER IF EXISTS update_productos_timestamp;
CREATE TRIGGER update_productos_timestamp 
AFTER UPDATE ON productos
BEGIN
    UPDATE productos SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para ofertas
DROP TRIGGER IF EXISTS update_ofertas_timestamp;
CREATE TRIGGER update_ofertas_timestamp 
AFTER UPDATE ON ofertas
BEGIN
    UPDATE ofertas SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para pedidos_venta
DROP TRIGGER IF EXISTS update_pedidos_venta_timestamp;
CREATE TRIGGER update_pedidos_venta_timestamp 
AFTER UPDATE ON pedidos_venta
BEGIN
    UPDATE pedidos_venta SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para pedidos_compra
DROP TRIGGER IF EXISTS update_pedidos_compra_timestamp;
CREATE TRIGGER update_pedidos_compra_timestamp 
AFTER UPDATE ON pedidos_compra
BEGIN
    UPDATE pedidos_compra SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para albaranes
DROP TRIGGER IF EXISTS update_albaranes_timestamp;
CREATE TRIGGER update_albaranes_timestamp 
AFTER UPDATE ON albaranes
BEGIN
    UPDATE albaranes SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para facturas
DROP TRIGGER IF EXISTS update_facturas_timestamp;
CREATE TRIGGER update_facturas_timestamp 
AFTER UPDATE ON facturas
BEGIN
    UPDATE facturas SET fecha_modificacion = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Reactivar foreign keys
PRAGMA foreign_keys = ON;

-- ============================================
-- DATOS INICIALES DE EJEMPLO
-- ============================================

-- Insertar clientes de ejemplo
INSERT OR IGNORE INTO clientes (id, nombre, cif_nif, direccion, codigo_postal, ciudad, telefono, email)
VALUES 
    (1, 'Cliente Ejemplo S.L.', 'B12345678', 'Calle Mayor 1', '28001', 'Madrid', '912345678', 'cliente@ejemplo.com'),
    (2, 'Comercial Prueba S.A.', 'A87654321', 'Avenida Central 25', '28002', 'Madrid', '913456789', 'comercial@prueba.com');

-- Insertar proveedores de ejemplo
INSERT OR IGNORE INTO proveedores (id, nombre, cif_nif, direccion, codigo_postal, ciudad, telefono, email)
VALUES 
    (1, 'Proveedor Ejemplo S.A.', 'A11223344', 'Avenida Principal 10', '08001', 'Barcelona', '934567890', 'proveedor@ejemplo.com'),
    (2, 'Suministros Beta S.L.', 'B55667788', 'Calle Comercio 50', '46001', 'Valencia', '963456789', 'suministros@beta.com');

-- Insertar productos de ejemplo
INSERT OR IGNORE INTO productos (id, codigo, nombre, descripcion, tipo, precio, stock_actual, stock_minimo)
VALUES 
    (1, 'PROD001', 'Producto Inventariable 1', 'Descripción del producto inventariable 1', 'inventariable', 25.00, 100, 10),
    (2, 'PROD002', 'Producto Inventariable 2', 'Descripción del producto inventariable 2', 'inventariable', 45.50, 50, 5),
    (3, 'PROD003', 'Producto Inventariable 3', 'Descripción del producto inventariable 3', 'inventariable', 15.75, 200, 20),
    (4, 'SERV001', 'Servicio de Consultoría', 'Servicio de consultoría profesional', 'servicio', 75.00, 0, 0),
    (5, 'SERV002', 'Servicio de Mantenimiento', 'Servicio de mantenimiento mensual', 'servicio', 120.00, 0, 0);

-- ============================================
-- VERIFICACIÓN
-- ============================================

-- Verificar tablas creadas
SELECT 'Tablas creadas correctamente' as resultado;
SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;

-- Verificar datos de ejemplo
SELECT 'Clientes insertados: ' || COUNT(*) FROM clientes;
SELECT 'Proveedores insertados: ' || COUNT(*) FROM proveedores;
SELECT 'Productos insertados: ' || COUNT(*) FROM productos;
