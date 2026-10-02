# Retentions

Sistema web para la gestión de compañías proveedoras y retenciones impositivas.
Está construido con Django y ofrece una interfaz web con modo claro/oscuro,
ABM, búsquedas, generación de PDF y exportación de reportes.

## Funcionalidades

### Compañías

- Alta, edición y baja lógica de proveedores.
- Restauración de proveedores inactivos.
- Búsqueda por CUIT, razón social, calle, localidad, provincia y condición.
- Filtro por compañías activas, inactivas o todas.
- Consulta de alícuotas desde el archivo mensual exportado.
- Carga y actualización de alícuotas desde archivos `.txt`.

### Retenciones

- Alta, edición y baja lógica.
- Restauración de retenciones inactivas.
- Identificación por año y número, por ejemplo `2026-0125`.
- Búsqueda por año/número, CUIT, comprobante, empresa y rango de fechas.
- Cálculo automático del importe a retener.
- Generación de certificados PDF.
- Exportación de archivos TXT, XLSX y ZIP.

## Requisitos

- Docker y Docker Compose.
- Opcionalmente Python 3.11 para ejecutar herramientas locales.

## Configuración

La configuración se toma desde variables de entorno. El archivo `.env` contiene
valores locales y está excluido de Git; nunca deben versionarse contraseñas ni
claves reales.

Variables principales:

```dotenv
DEBUG=1
SECRET_KEY=una-clave-local-unica
ALLOWED_HOSTS=127.0.0.1,localhost

DB_ENGINE=sqlite
DB_NAME=/app/db.sqlite3

REDIS_HOST=redis
REDIS_PORT=6379
```

Para MySQL:

```dotenv
DB_ENGINE=mysql
MYSQL_HOST=mariadb
MYSQL_DATABASE=nombre_base
MYSQL_USER=usuario
MYSQL_PASSWORD=contraseña
MYSQL_PORT=3306
```

En producción `SECRET_KEY` es obligatoria y `DEBUG` debe estar desactivado.

## Ejecución con Docker

Desde la raíz del proyecto:

```bash
docker compose -f docker-compose.dev.yml up --build
```

La aplicación queda disponible en:

```text
http://localhost:6001/adm/
```

El servicio de desarrollo utiliza:

- Django en `localhost:6001`.
- Redis en el servicio `redis`, puerto `6379`.
- SQLite en `db.sqlite3`.

El entrypoint ejecuta migraciones y luego intenta cargar el archivo mensual de
alícuotas. Si el archivo no existe, conserva los datos actuales y muestra un
aviso sin modificar las compañías.

## Comandos útiles

```bash
# Verificar configuración Django
docker compose -f docker-compose.dev.yml run --rm django python manage.py check

# Ejecutar pruebas
docker compose -f docker-compose.dev.yml run --rm django python manage.py test adm

# Verificar migraciones pendientes
docker compose -f docker-compose.dev.yml run --rm django python manage.py makemigrations --check --dry-run

# Cargar manualmente el diccionario de alícuotas
docker compose -f docker-compose.dev.yml run --rm django python manage.py load_dictionary
```

También puede ejecutarse la compilación sintáctica localmente:

```bash
python3 -m compileall -q apps config manage.py
```

## Archivo de alícuotas

La carga espera un archivo mensual con el formato:

```text
media/documents/ACREDITAN_MM-AAAA.txt
```

El archivo se procesa y sus datos se guardan en Redis bajo la clave
`company_dict`. La consulta superior de alícuotas utiliza esa fuente; la
búsqueda de listados utiliza la base de datos.

## Arquitectura

```text
config/
	settings.py       Configuración y variables de entorno
	urls.py            Rutas principales

apps/adm/
	models/            Company y Retention
	views/             Adaptadores HTTP y autenticación
	controller/        Compatibilidad HTTP y generación de respuestas
	services/          Reglas de negocio y acceso al dominio
	templates/         Vistas de compañías y retenciones
	tests.py           Pruebas funcionales y de servicios

static/
	css/               Tema, tablas, modales y responsive
	js/                Modales, filtros en vivo y cálculos
```

Las operaciones de dominio se encuentran principalmente en:

- `CompanyService`: búsqueda y ABM de compañías.
- `CompanyRateFileService`: consulta de alícuotas del archivo cacheado.
- `RetentionService`: búsqueda, numeración y ABM de retenciones.

## Seguridad

- Los archivos `.env`, certificados y credenciales están excluidos por
	`.gitignore`.
- Las eliminaciones son bajas lógicas y requieren `POST` con CSRF.
- Las retenciones se identifican por año y número para evitar colisiones entre
	períodos.
- En producción deben configurarse HTTPS, cookies seguras, hosts permitidos y
	una `SECRET_KEY` persistente y privada.

## Pruebas

La suite cubre actualmente búsquedas, creación, actualización, baja lógica,
restauración, formato de reportes y consulta de alícuotas desde cache.
