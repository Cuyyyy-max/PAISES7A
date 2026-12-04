# Sistema de Gestión de Países — Paises_7A

Aplicacion Flask con arquitectura de tres capas para administrar las tablas MySQL `paises` y `provincias` de la base existente `Paises_7A`.

## Arquitectura

- `presentation/`: interfaz Bootstrap, archivos estaticos y endpoints HTTP.
- `business/`: reglas de negocio, validaciones y control de relaciones.
- `data/`: conexion MySQL parametrizada y repositorios SQL.
- `database/`: scripts opcionales de esquema y carga inicial.

Las rutas no contienen consultas SQL; los repositorios concentran el acceso a datos.

## Requisitos

- Python 3.10 o superior.
- MySQL 8.x activo en `localhost:3306`.
- Base de datos existente llamada `Paises_7A`.

## Configuracion de MySQL

1. Verifica que MySQL este iniciado y que la base `Paises_7A` exista.
2. Ejecuta `database/schema.sql` dentro de esa base. El script no crea otra base de datos y usa `CREATE TABLE IF NOT EXISTS`.
3. Si la estructura ya existe, confirma que `paises` tenga `pais_id`, `pais_descripcion`, y `provincias` tenga `pro_id`, `pais_id`, `pro_descripcion`, con clave foranea de `provincias.pais_id` hacia `paises.pais_id`.
4. Copia `.env.example` a `.env` y configura un usuario MySQL propio y su contraseña. No se incluyen credenciales en el codigo.
5. Si quieres cargar los 20 paises y las provincias de Argentina, ejecuta una vez `database/seed.sql`. La carga evita repetir descripciones existentes y no se ejecuta al iniciar Flask.

## Instalar y ejecutar en Windows

Desde esta carpeta, en PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python app.py
```

Configura las variables `DB_USER` y `DB_PASSWORD` en `.env`; tambien puedes ajustar `DB_HOST`, `DB_PORT` y `DB_NAME`. La aplicacion usa `Paises_7A` como base predeterminada.

Abre <http://127.0.0.1:5000>.

Si PowerShell impide activar el entorno, ejecuta directamente:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Bootstrap 5 se carga desde CDN, por lo que la interfaz requiere acceso a internet para descargar sus estilos y componentes.

## Pruebas

```powershell
python -m pytest -q
```

Las pruebas unitarias verifican CRUD, validaciones, asociacion y filtro Master-Detail sin necesitar una instancia real de MySQL. Para validar persistencia real, ejecuta la aplicacion contra tu base `Paises_7A`.

## API

- `GET/POST /api/paises`
- `GET/PUT/DELETE /api/paises/<pais_id>`
- `GET /api/paises/<pais_id>/provincias`
- `GET /api/provincias?pais_id=<pais_id>`
- `GET/POST /api/provincias`
- `GET/PUT/DELETE /api/provincias/<pro_id>`

Los paises con provincias no se eliminan: la API responde `409` para proteger la relacion. Las descripciones se validan como obligatorias y limitadas a 50 caracteres.
