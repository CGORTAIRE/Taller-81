@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ==============================================
echo       NEXO - GESTOR DE TAREAS DJANGO
echo ==============================================
where py >nul 2>nul
if %errorlevel%==0 (set PYTHON=py) else (set PYTHON=python)
if not exist .venv (
  echo [1/4] Creando entorno virtual...
  %PYTHON% -m venv .venv
  if errorlevel 1 goto error
)
echo [2/4] Instalando dependencias...
call .venv\Scripts\python.exe -m pip install --upgrade pip
call .venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto error
echo [3/4] Preparando base de datos y cuentas demo...
call .venv\Scripts\python.exe manage.py migrate
if errorlevel 1 goto error
call .venv\Scripts\python.exe manage.py seed_demo
if errorlevel 1 goto error
echo [4/4] Iniciando servidor local...
echo Abre http://127.0.0.1:8000/ en tu navegador.
echo Para detener el servidor presiona CTRL+C.
start "NEXO - Navegador" http://127.0.0.1:8000/
call .venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
goto end
:error
echo.
echo Ocurrio un error. Verifica que Python 3.10 o superior este instalado y disponible en PATH.
pause
:end
