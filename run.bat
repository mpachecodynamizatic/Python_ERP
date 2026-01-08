@echo off
echo ================================================
echo  Iniciando ERP Generico
echo ================================================
echo.

REM Cambiar al directorio del proyecto
cd /d "%~dp0erp_generico"

REM Verificar si existe el entorno virtual
if not exist "venv" (
    echo [INFO] No se encontro el entorno virtual. Creando nuevo entorno...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] No se pudo crear el entorno virtual.
        echo [INFO] Asegurate de tener Python instalado y en el PATH.
        pause
        exit /b 1
    )
    echo [OK] Entorno virtual creado exitosamente.
    echo.
) else (
    echo [OK] Entorno virtual encontrado.
    echo.
)

REM Activar el entorno virtual
echo [INFO] Activando entorno virtual...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] No se pudo activar el entorno virtual.
    pause
    exit /b 1
)
echo [OK] Entorno virtual activado.
echo.

REM Actualizar pip
echo [INFO] Actualizando pip...
python -m pip install --upgrade pip --quiet
echo [OK] pip actualizado.
echo.

REM Instalar/Verificar requerimientos
echo [INFO] Verificando e instalando dependencias...
if exist "requirements.txt" (
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Hubo un problema al instalar las dependencias.
        pause
        exit /b 1
    )
    echo [OK] Dependencias instaladas correctamente.
    echo.
) else (
    echo [ADVERTENCIA] No se encontro el archivo requirements.txt
    echo.
)

REM Verificar si existe la base de datos
if not exist "instance\erp.db" (
    echo [INFO] Base de datos no encontrada. Inicializando...
    echo [INFO] Creando tablas de base de datos...
    python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all(); print('[OK] Base de datos creada')"
    echo.
    echo [INFO] Aplicando migraciones...
    flask db stamp head
    flask db migrate -m "Migracion inicial"
    flask db upgrade
    echo [OK] Migraciones aplicadas.
    echo.
) else (
    echo [INFO] Base de datos encontrada.
    echo [INFO] Verificando migraciones pendientes...
    flask db upgrade
    echo.
)

REM Iniciar la aplicacion
echo ================================================
echo  Iniciando aplicacion Flask...
echo ================================================
echo.
echo [INFO] La aplicacion estara disponible en: http://127.0.0.1:5000
echo [INFO] Presiona Ctrl+C para detener el servidor
echo.

python run.py

REM Si el script termina, desactivar el entorno virtual
deactivate
pause
