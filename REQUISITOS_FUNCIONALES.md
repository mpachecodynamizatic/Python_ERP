# REQUISITOS FUNCIONALES - ERP GENÉRICO

## 1. MÓDULO DE GESTIÓN DE CLIENTES Y PROVEEDORES

### 1.1 Gestión de Clientes

**RF-01: Alta de Cliente**
- El sistema permitirá dar de alta un nuevo cliente
- Campos obligatorios: Nombre/Razón Social, CIF/NIF, Email
- Campos opcionales: Dirección, Teléfono, Código Postal, Ciudad, País
- Validación: CIF/NIF único en el sistema
- Validación: Formato de email válido

**RF-02: Baja de Cliente**
- El sistema permitirá eliminar un cliente
- Restricción: No se podrá eliminar si tiene documentos asociados (ofertas, pedidos, albaranes, facturas)
- Se mostrará mensaje de confirmación antes de eliminar

**RF-03: Modificación de Cliente**
- El sistema permitirá editar todos los datos de un cliente existente
- Validaciones: mismas que en alta

**RF-04: Consulta de Clientes**
- Listado de todos los clientes con paginación
- Búsqueda por: nombre, CIF/NIF, email
- Filtrado por: activo/inactivo
- Visualización detallada de un cliente con historial de documentos

### 1.2 Gestión de Proveedores

**RF-05: Alta de Proveedor**
- El sistema permitirá dar de alta un nuevo proveedor
- Campos obligatorios: Nombre/Razón Social, CIF/NIF, Email
- Campos opcionales: Dirección, Teléfono, Código Postal, Ciudad, País
- Validación: CIF/NIF único en el sistema
- Validación: Formato de email válido

**RF-06: Baja de Proveedor**
- El sistema permitirá eliminar un proveedor
- Restricción: No se podrá eliminar si tiene pedidos de compra asociados
- Se mostrará mensaje de confirmación antes de eliminar

**RF-07: Modificación de Proveedor**
- El sistema permitirá editar todos los datos de un proveedor existente
- Validaciones: mismas que en alta

**RF-08: Consulta de Proveedores**
- Listado de todos los proveedores con paginación
- Búsqueda por: nombre, CIF/NIF, email
- Filtrado por: activo/inactivo
- Visualización detallada de un proveedor con historial de pedidos

---

## 2. MÓDULO DE GESTIÓN DE PRODUCTOS

### 2.1 Tipos de Productos

**RF-09: Productos Inventariables**
- Control de stock (cantidad disponible)
- Actualización automática de stock al generar albaranes
- Alertas de stock mínimo

**RF-10: Productos de Servicio**
- Sin control de stock
- Identificación clara como servicio

### 2.2 Operaciones con Productos

**RF-11: Alta de Producto**
- Campos obligatorios: Código (único), Nombre, Tipo (Inventariable/Servicio), Precio
- Campos opcionales: Descripción, Stock Mínimo (solo inventariables), Stock Actual (solo inventariables)
- Validación: Código único
- Validación: Precio > 0

**RF-12: Baja de Producto**
- El sistema permitirá eliminar un producto
- Restricción: No se podrá eliminar si está en documentos no finalizados
- Se mostrará mensaje de confirmación antes de eliminar

**RF-13: Modificación de Producto**
- El sistema permitirá editar todos los datos excepto el código
- Stock solo editable manualmente por ajustes de inventario

**RF-14: Consulta de Productos**
- Listado de todos los productos con paginación
- Búsqueda por: código, nombre
- Filtrado por: tipo (inventariable/servicio)
- Visualización de stock actual para inventariables
- Alertas visuales para productos con stock bajo el mínimo

**RF-15: Gestión de Stock**
- Registro de movimientos de stock (entradas/salidas)
- Histórico de movimientos de inventario
- Ajustes manuales de inventario con motivo

---

## 3. MÓDULO DE DOCUMENTOS COMERCIALES

### 3.1 Gestión de Ofertas

**RF-16: Crear Oferta**
- Campos obligatorios: Cliente, Fecha, Validez (días)
- Líneas de oferta: Producto, Cantidad, Precio unitario, Descuento (%), Total línea
- Cálculo automático: Subtotal, IVA, Total
- Estados: Borrador, Enviada, Aceptada, Rechazada

**RF-17: Editar Oferta**
- Solo editable en estado Borrador o Enviada
- Permitir agregar/eliminar/modificar líneas

**RF-18: Consultar Ofertas**
- Listado con filtros: cliente, estado, fecha
- Visualización detallada con todas las líneas
- Exportación a PDF

**RF-19: Convertir Oferta a Pedido**
- Solo ofertas en estado Aceptada
- Generar automáticamente pedido con mismos datos
- Cambiar estado oferta a "Convertida"

### 3.2 Gestión de Pedidos de Venta

**RF-20: Crear Pedido de Venta**
- Campos obligatorios: Cliente, Fecha, Fecha Entrega Estimada
- Líneas de pedido: Producto, Cantidad, Precio unitario, Descuento (%), Total línea
- Validación: Stock disponible para productos inventariables (advertencia)
- Estados: Pendiente, Parcialmente Servido, Servido, Cancelado

**RF-21: Editar Pedido de Venta**
- Editable solo en estado Pendiente
- No editable si ya tiene albaranes generados

**RF-22: Consultar Pedidos de Venta**
- Listado con filtros: cliente, estado, fecha
- Visualización detallada con líneas y albaranes generados

**RF-23: Cancelar Pedido de Venta**
- Solo pedidos en estado Pendiente sin albaranes

### 3.3 Gestión de Pedidos de Compra

**RF-24: Crear Pedido de Compra**
- Campos obligatorios: Proveedor, Fecha, Fecha Entrega Esperada
- Líneas de pedido: Producto, Cantidad, Precio unitario, Total línea
- Estados: Pendiente, Parcialmente Recibido, Recibido, Cancelado

**RF-25: Editar Pedido de Compra**
- Editable solo en estado Pendiente

**RF-26: Consultar Pedidos de Compra**
- Listado con filtros: proveedor, estado, fecha
- Visualización detallada con líneas

**RF-27: Recepcionar Pedido de Compra**
- Generar entrada de stock para productos inventariables
- Cambiar estado según cantidades recepcionadas

### 3.4 Gestión de Albaranes

**RF-28: Generar Albarán desde Pedido**
- Seleccionar pedido de venta
- Permitir servir cantidades parciales o totales
- Actualizar estado del pedido automáticamente
- Descontar stock para productos inventariables
- Estados: Borrador, Confirmado, Facturado

**RF-29: Editar Albarán**
- Solo editable en estado Borrador

**RF-30: Consultar Albaranes**
- Listado con filtros: cliente, estado, fecha
- Visualización detallada con líneas
- Exportación a PDF

**RF-31: Confirmar Albarán**
- Cambiar estado a Confirmado
- Bloquear edición

### 3.5 Gestión de Facturas

**RF-32: Generar Factura desde Albaranes**
- Seleccionar uno o varios albaranes del mismo cliente
- Solo albaranes en estado Confirmado y no facturados
- Generar factura con todas las líneas de los albaranes seleccionados
- Numeración automática y secuencial
- Estados: Borrador, Emitida, Cobrada, Anulada

**RF-33: Generar Factura desde Pedido**
- Para servicios sin albarán
- Generar factura directamente desde pedido

**RF-34: Editar Factura**
- Solo editable en estado Borrador

**RF-35: Consultar Facturas**
- Listado con filtros: cliente, estado, fecha
- Visualización detallada con líneas y albaranes origen
- Exportación a PDF

**RF-36: Emitir Factura**
- Cambiar estado a Emitida
- Bloquear edición
- Generar número definitivo si estaba como serie/ejercicio

**RF-37: Registrar Cobro de Factura**
- Cambiar estado a Cobrada
- Registrar fecha y método de cobro

---

## 4. FLUJO DE CONVERSIÓN DE DOCUMENTOS

**RF-38: Flujo Oferta → Pedido**
- Desde oferta aceptada, botón "Convertir a Pedido"
- Copiar todas las líneas manteniendo precios y descuentos
- Enlace bidireccional entre documentos

**RF-39: Flujo Pedido → Albarán**
- Desde pedido de venta, botón "Generar Albarán"
- Permitir servir cantidades parciales
- Actualizar cantidades pendientes en pedido
- Enlace bidireccional entre documentos

**RF-40: Flujo Albarán → Factura**
- Desde vista de albaranes, seleccionar múltiples albaranes
- Botón "Generar Factura"
- Agrupar líneas en una única factura
- Enlace bidireccional entre documentos

**RF-41: Flujo Pedido → Factura (Directo)**
- Para servicios o casos especiales
- Desde pedido, botón "Facturar Directamente"
- No genera albarán intermedio

---

## 5. REQUISITOS DE INTERFAZ

**RF-42: Dashboard Principal**
- Resumen de ventas del mes
- Pedidos pendientes de servir
- Facturas pendientes de cobro
- Productos con stock bajo mínimo
- Gráficos de ventas

**RF-43: Navegación**
- Menú lateral con módulos: Dashboard, Clientes, Proveedores, Productos, Ventas (Ofertas, Pedidos, Albaranes, Facturas), Compras
- Breadcrumbs en cada vista
- Búsqueda global

**RF-44: Formularios**
- Validación en tiempo real
- Mensajes de error claros
- Campos obligatorios marcados visualmente
- Autocompletado en selección de clientes/productos

**RF-45: Listados**
- Paginación (25, 50, 100 registros por página)
- Ordenación por columnas
- Búsqueda y filtrado
- Acciones rápidas (editar, eliminar, ver detalle)

**RF-46: Responsive Design**
- Adaptación a dispositivos móviles y tablets
- Uso de plantilla SmartAdmin

---

## 6. REQUISITOS DE VALIDACIÓN

**RF-47: Validaciones de Formato**
- CIF/NIF: formato válido español
- Email: formato válido
- Teléfono: solo números y caracteres permitidos (+, -)
- Fechas: formato válido, fechas de entrega futuras

**RF-48: Validaciones de Negocio**
- No permitir cantidades negativas
- No permitir precios negativos o cero
- Stock suficiente al generar albaranes (advertencia, no bloqueo)
- Verificar que documentos origen estén en estado correcto para conversión

**RF-49: Validaciones de Integridad**
- Unicidad de códigos (clientes, proveedores, productos)
- Referencias válidas entre documentos
- Estado válido para cada operación

---

## 7. REQUISITOS DE SEGURIDAD Y AUDITORÍA

**RF-50: Auditoría de Cambios**
- Registro de fecha de creación en todos los documentos
- Registro de fecha de última modificación
- Usuario que creó/modificó (para futuras ampliaciones)

**RF-51: Validación de Datos**
- Prevención de inyección SQL
- Sanitización de entradas
- Validación server-side de todos los formularios

---

## 8. REQUISITOS DE EXPORTACIÓN

**RF-52: Exportación de Documentos**
- Ofertas, albaranes y facturas exportables a PDF
- Formato profesional con logotipo y datos de empresa
- Plantilla configurable

**RF-53: Exportación de Listados**
- Exportar listados a Excel/CSV
- Mantener filtros aplicados en la exportación

---

## 9. REQUISITOS DE CONFIGURACIÓN

**RF-54: Datos de Empresa**
- Configuración de datos de la empresa emisora
- Razón social, CIF, dirección, teléfono, email
- Logotipo para documentos

**RF-55: Configuración de Documentos**
- Series de numeración para facturas
- Prefijos para otros documentos
- IVA por defecto (configurable)

**RF-56: Configuración de Stock**
- Activar/desactivar alertas de stock
- Configurar nivel de alerta por defecto

---

## RESUMEN DE REQUISITOS

- **Total de Requisitos Funcionales**: 56
- **Módulo Clientes/Proveedores**: 8 RF
- **Módulo Productos**: 7 RF
- **Módulo Documentos Comerciales**: 22 RF
- **Flujo de Conversión**: 4 RF
- **Interfaz**: 5 RF
- **Validaciones**: 3 RF
- **Seguridad**: 2 RF
- **Exportación**: 2 RF
- **Configuración**: 3 RF
