# Sistema de Autenticación y Gestión de Usuarios

## 🔐 Características

El sistema ERP ahora incluye un completo sistema de autenticación y gestión de usuarios con las siguientes funcionalidades:

### Funcionalidades de Autenticación
- ✅ Login y Logout de usuarios
- ✅ Sesiones persistentes (recordar usuario)
- ✅ Contraseñas encriptadas con Werkzeug
- ✅ Protección de rutas con decoradores
- ✅ Control de acceso basado en roles

### Gestión de Usuarios (Solo Administradores)
- ✅ Crear nuevos usuarios
- ✅ Editar información de usuarios
- ✅ Activar/Desactivar usuarios
- ✅ Eliminar usuarios
- ✅ Asignar roles y permisos
- ✅ Ver último acceso y estadísticas

### Perfiles de Usuario
- ✅ Ver información del perfil personal
- ✅ Cambiar contraseña propia
- ✅ Actualizar datos personales

## 👥 Roles de Usuario

El sistema incluye 4 roles con diferentes niveles de permisos:

| Rol | Permisos | Descripción |
|-----|----------|-------------|
| **Admin** | Todos | Control total del sistema, gestión de usuarios |
| **Gerente** | Editar/Eliminar | Puede gestionar datos pero no usuarios |
| **Vendedor** | Editar | Puede editar registros existentes |
| **Usuario** | Ver | Solo puede visualizar información |

## 🚀 Inicio Rápido

### 1. Instalar Dependencias

El archivo `run.bat` automáticamente instalará las nuevas dependencias:
- Flask-Login==0.6.3
- Werkzeug==3.0.1

O manualmente:
```bash
pip install Flask-Login==0.6.3 Werkzeug==3.0.1
```

### 2. Ejecutar Migraciones

Crear la migración para la tabla de usuarios:
```bash
cd erp_generico
flask db migrate -m "Agregar tabla de usuarios"
flask db upgrade
```

### 3. Crear Usuario Administrador

**Opción 1 - Automático:**
Al ejecutar `run.py`, si no existe ningún usuario, se creará automáticamente el usuario admin.

**Opción 2 - Manual:**
```bash
python crear_admin.py
```

**Credenciales por defecto:**
- Usuario: `admin`
- Contraseña: `admin123`

⚠️ **IMPORTANTE:** Cambia la contraseña después del primer login.

### 4. Iniciar la Aplicación

```bash
# Opción 1: Usar run.bat (Windows)
run.bat

# Opción 2: Python directo
python run.py
```

## 📱 URLs del Sistema

| Ruta | Descripción | Acceso |
|------|-------------|--------|
| `/auth/login` | Iniciar sesión | Público |
| `/auth/logout` | Cerrar sesión | Autenticado |
| `/auth/perfil` | Ver perfil personal | Autenticado |
| `/auth/cambiar-password` | Cambiar contraseña | Autenticado |
| `/auth/usuarios` | Listar usuarios | Admin |
| `/auth/usuarios/nuevo` | Crear usuario | Admin |
| `/auth/usuarios/<id>/editar` | Editar usuario | Admin |
| `/auth/usuarios/<id>/eliminar` | Eliminar usuario | Admin |

## 🔒 Proteger Rutas

Para proteger rutas existentes, añade los decoradores correspondientes:

```python
from flask_login import login_required
from app.controllers.auth import admin_required, gerente_required

# Requiere estar autenticado
@bp.route('/ruta')
@login_required
def mi_ruta():
    pass

# Requiere ser administrador
@bp.route('/ruta-admin')
@login_required
@admin_required
def ruta_admin():
    pass

# Requiere ser gerente o superior
@bp.route('/ruta-gerente')
@login_required
@gerente_required
def ruta_gerente():
    pass
```

## 👤 Uso del Usuario Actual

En controladores:
```python
from flask_login import current_user

# Verificar si está autenticado
if current_user.is_authenticated:
    print(f"Usuario: {current_user.username}")

# Verificar roles
if current_user.es_admin():
    # Código solo para admins
    pass

if current_user.puede_editar():
    # Código para quienes pueden editar
    pass
```

En templates:
```html
{% if current_user.is_authenticated %}
    <p>Bienvenido {{ current_user.nombre }}</p>
    
    {% if current_user.es_admin() %}
        <!-- Contenido solo para admins -->
    {% endif %}
{% endif %}
```

## 🛡️ Seguridad

- ✅ Contraseñas hasheadas con SHA-256
- ✅ Protección CSRF en formularios
- ✅ Sesiones seguras con SECRET_KEY
- ✅ Validación de permisos en servidor
- ✅ Tokens de sesión aleatorios

## 📊 Modelo de Usuario

```python
class Usuario:
    id              # ID único
    username        # Nombre de usuario (único)
    email           # Email (único)
    password_hash   # Contraseña encriptada
    nombre          # Nombre real
    apellidos       # Apellidos
    telefono        # Teléfono
    rol             # admin, gerente, vendedor, usuario
    activo          # Estado del usuario
    fecha_creacion  # Fecha de registro
    ultimo_acceso   # Última sesión
    notas           # Notas administrativas
```

## 🔄 Próximas Mejoras

- [ ] Recuperación de contraseña por email
- [ ] Autenticación de dos factores (2FA)
- [ ] Historial de actividad de usuarios
- [ ] Políticas de contraseñas más estrictas
- [ ] Bloqueo por intentos fallidos
- [ ] Sesiones con tiempo de expiración

## 📝 Notas Adicionales

1. **Primera vez:** Al ejecutar la aplicación por primera vez, se creará automáticamente el usuario admin
2. **Cambiar contraseña:** Accede a tu perfil y usa la opción "Cambiar Contraseña"
3. **Olvidé mi contraseña:** Ejecuta `python crear_admin.py` para restablecer la del admin
4. **Crear usuarios:** Solo los administradores pueden crear y gestionar usuarios

## 🆘 Solución de Problemas

### Error: "No module named 'flask_login'"
```bash
pip install Flask-Login==0.6.3
```

### No puedo acceder - olvidé la contraseña
```bash
python crear_admin.py
```

### Error en migraciones
```bash
flask db stamp head
flask db migrate -m "Agregar usuarios"
flask db upgrade
```

### La tabla usuarios no existe
```bash
flask db upgrade
```
O reinicia la aplicación, `run.py` creará las tablas automáticamente.
