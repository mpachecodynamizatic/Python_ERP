# DIAGRAMAS DE FLUJO Y VISUALIZACIONES - ERP GENÉRICO

## 1. FLUJO PRINCIPAL DEL SISTEMA

```
┌─────────────────────────────────────────────────────────────────────────┐
│                          INICIO: CLIENTE                                │
│                  Un cliente solicita productos/servicios                │
└──────────────────────────────┬──────────────────────────────────────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │  CREAR OFERTA        │
                    │  - Productos         │
                    │  - Cantidades        │
                    │  - Precios           │
                    │  - Descuentos        │
                    │  - Validez (15 días) │
                    └──────────┬───────────┘
                               │
                ┌──────────────┴──────────────┐
                │                             │
                ▼                             ▼
    ┌──────────────────┐          ┌─────────────────┐
    │ Cliente RECHAZA  │          │ Cliente ACEPTA  │
    │ Estado: Rechazada│          │ Estado: Aceptada│
    └──────────────────┘          └────────┬────────┘
         (Fin del flujo)                   │
                                           ▼
                               ┌────────────────────┐
                               │ CONVERTIR A PEDIDO │
                               │ - Copia datos      │
                               │ - Fecha entrega    │
                               │ Estado: Pendiente  │
                               └─────────┬──────────┘
                                         │
                                         ▼
                            ┌────────────────────────┐
                            │ PREPARAR MERCANCÍA     │
                            │ - Verificar stock      │
                            │ - Reservar productos   │
                            └──────────┬─────────────┘
                                       │
                                       ▼
                            ┌──────────────────────┐
                            │ GENERAR ALBARÁN      │
                            │ - Total o parcial    │
                            │ - Descontar stock    │
                            │ - Registrar salida   │
                            │ Estado: Confirmado   │
                            └──────────┬───────────┘
                                       │
                                       ▼
                            ┌──────────────────────┐
                            │ GENERAR FACTURA      │
                            │ - Desde albarán(es)  │
                            │ - Número automático  │
                            │ - Fecha vencimiento  │
                            │ Estado: Emitida      │
                            └──────────┬───────────┘
                                       │
                                       ▼
                            ┌──────────────────────┐
                            │ REGISTRAR COBRO      │
                            │ - Fecha cobro        │
                            │ - Método de pago     │
                            │ Estado: Cobrada      │
                            └──────────────────────┘
                                       │
                                       ▼
                            ┌──────────────────────┐
                            │   FIN DEL CICLO      │
                            └──────────────────────┘
```

---

## 2. FLUJO DE GESTIÓN DE STOCK

```
┌─────────────────────────────────────────────────────────────────┐
│                    MOVIMIENTOS DE STOCK                          │
└─────────────────────────────────────────────────────────────────┘

┌──────────────────────┐
│ ENTRADA DE STOCK     │
│ (Aumenta inventario) │
└──────────┬───────────┘
           │
    ┌──────┴──────┬────────────┬─────────────┐
    │             │            │             │
    ▼             ▼            ▼             ▼
┌────────┐  ┌─────────┐  ┌─────────┐  ┌──────────┐
│Compra a│  │Devolución│  │Ajuste   │  │Producción│
│Proveedor  │Cliente   │  │Manual   │  │Interna   │
└────────┘  └─────────┘  └─────────┘  └──────────┘
    │             │            │             │
    └──────┬──────┴────────────┴─────────────┘
           │
           ▼
┌──────────────────────┐
│ PRODUCTO             │
│ Stock Actual: 100    │
└──────────┬───────────┘
           │
    ┌──────┴──────┬────────────┬─────────────┐
    │             │            │             │
    ▼             ▼            ▼             ▼
┌────────┐  ┌─────────┐  ┌─────────┐  ┌──────────┐
│Venta a │  │Devolución│  │Ajuste   │  │Mermas/   │
│Cliente │  │Proveedor│  │Manual   │  │Roturas   │
└────────┘  └─────────┘  └─────────┘  └──────────┘
    │             │            │             │
    └──────┬──────┴────────────┴─────────────┘
           │
           ▼
┌──────────────────────┐
│ SALIDA DE STOCK      │
│ (Disminuye inventario)│
└──────────────────────┘
           │
           ▼
┌──────────────────────────┐
│ MOVIMIENTO REGISTRADO    │
│ - Tipo: entrada/salida   │
│ - Cantidad               │
│ - Stock anterior         │
│ - Stock nuevo            │
│ - Documento origen       │
│ - Fecha y hora           │
└──────────────────────────┘
           │
           ▼
┌──────────────────────────┐
│ ¿Stock < Stock Mínimo?   │
└──────┬───────────────────┘
       │
    ┌──┴──┐
    │ SÍ  │
    └──┬──┘
       │
       ▼
┌──────────────────────────┐
│ ALERTA EN DASHBOARD      │
│ "Producto con stock bajo"│
└──────────────────────────┘
```

---

## 3. ARQUITECTURA DE CAPAS

```
┌─────────────────────────────────────────────────────────────────────┐
│                         CAPA DE PRESENTACIÓN                         │
│  ┌────────────┐  ┌──────────┐  ┌───────────┐  ┌──────────────┐    │
│  │  Cliente   │  │Proveedor │  │ Producto  │  │  Documentos  │    │
│  │ Controller │  │Controller│  │Controller │  │  Controllers │    │
│  └─────┬──────┘  └────┬─────┘  └─────┬─────┘  └──────┬───────┘    │
└────────┼──────────────┼──────────────┼────────────────┼────────────┘
         │              │              │                │
         │  HTTP Requests (GET/POST)   │                │
         │              │              │                │
┌────────┼──────────────┼──────────────┼────────────────┼────────────┐
│        │              │              │                │             │
│    ┌───▼──────┐  ┌───▼────────┐  ┌─▼──────────┐  ┌──▼──────────┐ │
│    │ Cliente  │  │ Proveedor  │  │  Producto  │  │  Documento  │ │
│    │ Service  │  │  Service   │  │  Service   │  │   Service   │ │
│    └────┬─────┘  └─────┬──────┘  └──────┬─────┘  └──────┬──────┘ │
│         │              │                 │                │         │
│         │   ┌──────────▼──────┐    ┌────▼─────┐    ┌────▼──────┐ │
│         │   │    Stock         │    │Conversion│    │    PDF    │ │
│         │   │    Service       │    │ Service  │    │  Service  │ │
│         │   └──────────────────┘    └──────────┘    └───────────┘ │
│         │                                                           │
│         │              CAPA DE LÓGICA DE NEGOCIO                   │
└─────────┼───────────────────────────────────────────────────────────┘
          │
          │  ORM Operations (SQLAlchemy)
          │
┌─────────┼───────────────────────────────────────────────────────────┐
│         │                                                             │
│    ┌────▼──────┐  ┌───────────┐  ┌──────────┐  ┌──────────────┐   │
│    │  Cliente  │  │ Proveedor │  │ Producto │  │    Oferta    │   │
│    │   Model   │  │   Model   │  │  Model   │  │    Model     │   │
│    └───────────┘  └───────────┘  └──────────┘  └──────────────┘   │
│                                                                      │
│    ┌───────────┐  ┌───────────┐  ┌──────────┐  ┌──────────────┐   │
│    │  Pedido   │  │  Albarán  │  │ Factura  │  │ Movimiento   │   │
│    │   Model   │  │   Model   │  │  Model   │  │    Stock     │   │
│    └───────────┘  └───────────┘  └──────────┘  └──────────────┘   │
│                                                                      │
│                      CAPA DE ACCESO A DATOS                         │
└──────────────────────────────────┬───────────────────────────────────┘
                                   │
                                   │  SQL Queries
                                   │
                            ┌──────▼──────┐
                            │   SQLite    │
                            │  Database   │
                            │   erp.db    │
                            └─────────────┘
```

---

## 4. MODELO ENTIDAD-RELACIÓN SIMPLIFICADO

```
┌──────────────┐              ┌───────────────┐
│   CLIENTE    │1           N │    OFERTA     │
│--------------│──────────────│---------------│
│ id (PK)      │              │ id (PK)       │
│ nombre       │              │ numero        │
│ cif_nif      │              │ cliente_id(FK)│
│ email        │              │ fecha         │
└──────┬───────┘              │ estado        │
       │                      │ total         │
       │1                     └───────┬───────┘
       │                              │
       │                              │1
       │                              │
       │                      ┌───────▼───────┐
       │                      │ PEDIDO_VENTA  │
       │                   N  │---------------│
       │───────────────────── │ id (PK)       │
       │                      │ numero        │
       │                      │ cliente_id(FK)│
       │                      │ oferta_id (FK)│
       │                      │ estado        │
       │                      └───────┬───────┘
       │                              │
       │                              │1
       │                              │
       │                      ┌───────▼───────┐
       │                      │   ALBARÁN     │
       │                   N  │---------------│
       │───────────────────── │ id (PK)       │
       │                      │ numero        │
       │                      │ cliente_id(FK)│
       │                      │ pedido_id (FK)│
       │                      │ estado        │
       │                      └───────┬───────┘
       │                              │
       │                              │N
       │                              │
       │                      ┌───────▼───────┐
       │                      │   FACTURA     │
       │                   N  │---------------│
       └───────────────────── │ id (PK)       │
                              │ numero        │
                              │ cliente_id(FK)│
                              │ estado        │
                              └───────────────┘


┌──────────────┐
│  PROVEEDOR   │
│--------------│
│ id (PK)      │1
│ nombre       │
│ cif_nif      │
│ email        │
└──────┬───────┘
       │
       │N
       │
┌──────▼───────────┐
│ PEDIDO_COMPRA    │
│------------------│
│ id (PK)          │
│ numero           │
│ proveedor_id(FK) │
│ estado           │
└──────────────────┘


┌──────────────┐              ┌──────────────────┐
│  PRODUCTO    │1           N │ MOVIMIENTO_STOCK │
│--------------│──────────────│------------------│
│ id (PK)      │              │ id (PK)          │
│ codigo       │              │ producto_id (FK) │
│ nombre       │              │ tipo             │
│ tipo         │              │ cantidad         │
│ precio       │              │ stock_anterior   │
│ stock_actual │              │ stock_nuevo      │
│ stock_minimo │              │ fecha            │
└──────────────┘              └──────────────────┘
```

---

## 5. FLUJO DE INTERACCIÓN USUARIO

```
┌──────────┐
│ USUARIO  │
└─────┬────┘
      │
      │ 1. Accede a URL
      ▼
┌─────────────────┐
│   NAVEGADOR     │
│  (Frontend)     │
└─────┬───────────┘
      │
      │ 2. GET /clientes/crear
      ▼
┌──────────────────┐
│    FLASK         │
│   ROUTING        │
└─────┬────────────┘
      │
      │ 3. Llama a controller
      ▼
┌──────────────────┐
│  CONTROLLER      │
│ clientes.crear() │
└─────┬────────────┘
      │
      │ 4. Renderiza formulario
      ▼
┌──────────────────┐
│   TEMPLATE       │
│ crear.html       │
└─────┬────────────┘
      │
      │ 5. Muestra formulario
      ▼
┌──────────────────┐
│   NAVEGADOR      │
│  (Formulario)    │
└─────┬────────────┘
      │
      │ 6. Usuario completa y envía
      │    POST /clientes/crear
      ▼
┌──────────────────┐
│    FLASK         │
│   ROUTING        │
└─────┬────────────┘
      │
      │ 7. Llama a controller
      ▼
┌──────────────────┐
│  CONTROLLER      │
│ Valida form      │
└─────┬────────────┘
      │
      │ 8. Llama a service
      ▼
┌──────────────────┐
│    SERVICE       │
│ ClienteService   │
│ .crear()         │
└─────┬────────────┘
      │
      │ 9. Valida negocio
      │    (CIF único, etc.)
      ▼
┌──────────────────┐
│     MODEL        │
│ Cliente(datos)   │
└─────┬────────────┘
      │
      │ 10. db.session.add()
      │     db.session.commit()
      ▼
┌──────────────────┐
│   BASE DATOS     │
│ INSERT INTO...   │
└─────┬────────────┘
      │
      │ 11. Retorna éxito
      ▼
┌──────────────────┐
│    SERVICE       │
│ return cliente   │
└─────┬────────────┘
      │
      │ 12. Retorna a controller
      ▼
┌──────────────────┐
│  CONTROLLER      │
│ flash(success)   │
│ redirect()       │
└─────┬────────────┘
      │
      │ 13. Redirige
      ▼
┌──────────────────┐
│   NAVEGADOR      │
│ /clientes/1      │
│ Mensaje: OK      │
└──────────────────┘
```

---

## 6. DASHBOARD - WIDGETS Y KPIs

```
┌─────────────────────────────────────────────────────────────────────┐
│                         DASHBOARD PRINCIPAL                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐       │
│  │ VENTAS MES     │  │ PEDIDOS PEND.  │  │ FACTURAS PEND. │       │
│  │ ---------------│  │ ---------------│  │ ---------------│       │
│  │   25,430.50 €  │  │       12       │  │    8,750.00 €  │       │
│  │   ↑ +15.3%     │  │                │  │      5 docs    │       │
│  └────────────────┘  └────────────────┘  └────────────────┘       │
│                                                                      │
│  ┌────────────────┐  ┌──────────────────────────────────────────┐ │
│  │ STOCK BAJO     │  │     GRÁFICO DE VENTAS (12 meses)         │ │
│  │ ---------------│  │ ───────────────────────────────────────── │ │
│  │   3 productos  │  │                                     ▄▄    │ │
│  │   ⚠️ ALERTAS   │  │                                 ▄▄  ██    │ │
│  └────────────────┘  │                             ▄▄  ██  ██    │ │
│                      │                         ▄▄  ██  ██  ██    │ │
│                      │                     ▄▄  ██  ██  ██  ██    │ │
│                      │                 ▄▄  ██  ██  ██  ██  ██    │ │
│                      │ ──────────────────────────────────────── │ │
│                      │ Ene Feb Mar Abr May Jun Jul Ago Sep Oct  │ │
│                      └──────────────────────────────────────────┘ │
│                                                                      │
│  ┌────────────────────────────────────────────────────────────────┐│
│  │          ÚLTIMAS FACTURAS EMITIDAS                             ││
│  │ ──────────────────────────────────────────────────────────────││
│  │ F-2026/001 | Cliente A | 1,250.00 € | 01/01/2026 | [Ver][PDF]││
│  │ F-2026/002 | Cliente B | 2,450.50 € | 02/01/2026 | [Ver][PDF]││
│  │ F-2026/003 | Cliente C | 890.00 €   | 03/01/2026 | [Ver][PDF]││
│  └────────────────────────────────────────────────────────────────┘│
│                                                                      │
│  ┌────────────────────────────────────────────────────────────────┐│
│  │          PRODUCTOS MÁS VENDIDOS (Este mes)                     ││
│  │ ──────────────────────────────────────────────────────────────││
│  │ 1. Producto A ████████████████ 45 uds                         ││
│  │ 2. Producto B ██████████ 32 uds                               ││
│  │ 3. Producto C ████████ 28 uds                                 ││
│  │ 4. Servicio X ██████ 18 uds                                   ││
│  │ 5. Producto D ████ 12 uds                                     ││
│  └────────────────────────────────────────────────────────────────┘│
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 7. ESTADOS DE DOCUMENTOS

```
OFERTA
──────
┌─────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐     ┌─────────────┐
│Borrador │ ──▶ │ Enviada  │ ──▶ │ Aceptada │ ──▶ │Convertida│     │  Rechazada  │
└─────────┘     └──────────┘     └──────────┘     └──────────┘     └─────────────┘
                                       │                                    │
                                       └────────────────────────────────────┘
                                                  (Estados finales)

PEDIDO VENTA/COMPRA
───────────────────
┌──────────┐     ┌──────────────────────┐     ┌──────────┐     ┌──────────┐
│Pendiente │ ──▶ │Parcialmente Servido  │ ──▶ │ Servido  │     │Cancelado │
└──────────┘     └──────────────────────┘     └──────────┘     └──────────┘
                            │                        │                │
                            └────────────────────────┴────────────────┘
                                        (Estados finales)

ALBARÁN
───────
┌─────────┐     ┌────────────┐     ┌───────────┐
│Borrador │ ──▶ │Confirmado  │ ──▶ │ Facturado │
└─────────┘     └────────────┘     └───────────┘

FACTURA
───────
┌─────────┐     ┌─────────┐     ┌─────────┐     ┌─────────┐
│Borrador │ ──▶ │ Emitida │ ──▶ │ Cobrada │     │ Anulada │
└─────────┘     └─────────┘     └─────────┘     └─────────┘
                                      │               │
                                      └───────────────┘
                                      (Estados finales)
```

---

## 8. PROCESO DE TRAZABILIDAD

```
┌─────────────────────────────────────────────────────────────────────┐
│                    TRAZABILIDAD COMPLETA                             │
└─────────────────────────────────────────────────────────────────────┘

Documento: FACTURA F-2026/001
Cliente: Cliente Ejemplo S.L.
Total: 1,452.50 €

┌──────────────────────────────────────────────────────────────┐
│ ORIGEN: OFERTA O-2026/001                                    │
│ - Creada: 10/12/2025                                         │
│ - Válida hasta: 25/12/2025                                   │
│ - Estado: Convertida                                         │
│ - Total: 1,452.50 €                                          │
└────────────────┬─────────────────────────────────────────────┘
                 │
                 │ (Conversión automática)
                 ▼
┌──────────────────────────────────────────────────────────────┐
│ PEDIDO PV-2026/001                                           │
│ - Creado: 20/12/2025                                         │
│ - Entrega estimada: 05/01/2026                               │
│ - Estado: Servido                                            │
│ - Total: 1,452.50 €                                          │
│ - Origen: Oferta O-2026/001                                  │
└────────────────┬─────────────────────────────────────────────┘
                 │
                 │ (Generación de albarán)
                 ▼
┌──────────────────────────────────────────────────────────────┐
│ ALBARÁN A-2026/001                                           │
│ - Fecha: 05/01/2026                                          │
│ - Estado: Facturado                                          │
│ - Movimientos de stock: 3 productos                          │
│ - Total: 1,452.50 €                                          │
│ - Origen: Pedido PV-2026/001                                 │
└────────────────┬─────────────────────────────────────────────┘
                 │
                 │ (Facturación)
                 ▼
┌──────────────────────────────────────────────────────────────┐
│ FACTURA F-2026/001                                           │
│ - Fecha emisión: 05/01/2026                                  │
│ - Vencimiento: 04/02/2026                                    │
│ - Estado: Emitida                                            │
│ - Total: 1,452.50 €                                          │
│ - Origen: Albarán A-2026/001                                 │
└──────────────────────────────────────────────────────────────┘

Movimientos de Stock generados:
├─ PROD001: -10 uds (Albarán A-2026/001)
├─ PROD002: -5 uds (Albarán A-2026/001)
└─ SERV001: 0 (es servicio, no afecta stock)
```

---

## CONCLUSIÓN

Estos diagramas proporcionan una visión visual completa de:

✅ **Flujos de trabajo**: Desde la oferta hasta el cobro  
✅ **Arquitectura**: Separación clara de responsabilidades  
✅ **Modelo de datos**: Relaciones entre entidades  
✅ **Interacciones**: Cómo fluye la información  
✅ **Dashboard**: Información en tiempo real  
✅ **Estados**: Transiciones válidas  
✅ **Trazabilidad**: Seguimiento completo de documentos  

Estos diagramas complementan la documentación escrita y facilitan la comprensión del sistema.
