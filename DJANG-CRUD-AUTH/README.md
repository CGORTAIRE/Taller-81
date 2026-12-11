# NEXO — Gestor de tareas Django

Proyecto local basado en el Taller Ejercicio 81. Incluye autenticación, registro, CRUD de tareas, tareas importantes, pendientes/completadas y panel Django Admin. Interfaz responsive con diseño visual propio.

## Inicio rápido en Windows
1. Instala Python 3.10 o superior desde https://www.python.org/downloads/ (activa la opción **Add Python to PATH**).
2. Descomprime la carpeta `DJANG-CRUD-AUTH`.
3. Haz doble clic en `INICIAR_WINDOWS.bat`.
4. Espera a que se instalen las dependencias y se prepare SQLite. Se abrirá el navegador en http://127.0.0.1:8000/.

El primer inicio requiere conexión a Internet para instalar Django. Los siguientes inicios reutilizan el entorno virtual y la base de datos.

## Cuentas locales de demostración

| Tipo | Usuario | Contraseña |
|---|---|---|
| Usuario normal | `demo` | `Demo2026!` |
| Administrador Django | `admin` | `Admin2026!` |

Panel de administración: http://127.0.0.1:8000/admin/

El comando `seed_demo` crea las cuentas y cinco tareas de ejemplo de forma idempotente: tres pendientes (una importante) y dos completadas. La base SQLite `db.sqlite3` se genera automáticamente en la primera ejecución dentro de esta carpeta.

## Funcionalidades
- Registro, inicio y cierre de sesión.
- Crear, editar, eliminar y consultar tareas.
- Completar y reabrir tareas.
- Listas independientes de pendientes y completadas.
- Indicador de tareas importantes y búsqueda en pendientes.
- Protección de vistas y aislamiento: cada usuario ve y modifica únicamente sus propias tareas.
- Django Admin para gestionar usuarios y tareas.

## Ejecución manual (opcional)
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

## Notas
- Base de datos: SQLite (`db.sqlite3`).
- Para uso local/educativo. Antes de publicar en Internet, cambia `SECRET_KEY`, configura `DEBUG=False`, `ALLOWED_HOSTS`, HTTPS y credenciales seguras.
- La contraseña de demostración del administrador es pública dentro de este paquete; cámbiala si el proyecto se expone fuera de tu equipo.
