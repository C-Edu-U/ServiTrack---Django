# Sistema de Registro de Servicios

Sistema Django para gestión de servicios técnicos con autenticación, permisos por grupos, y reportes.

## Requisitos

- Python 3.11+
- Django 5.x
- SQLite (incluido con Python)
- Git (para clonar el repositorio)

## Instalación

1. **Clonar el repositorio**
```bash
git clone <URL_DEL_REPOSITORIO>
cd ServiTrack---Django-main
```

2. **Crear y activar entorno virtual**
```bash
python -m venv .venv
.\.venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
.\.venv\Scripts\pip install --upgrade pip
.\.venv\Scripts\pip install -r requirements.txt
```

4. **Ejecutar migraciones**
```bash
.\.venv\Scripts\python manage.py migrate
```

5. **Cargar datos iniciales**
```bash
.\.venv\Scripts\python manage.py loaddata fixtures/catalog_initial.json
```

6. **Crear superusuario**
```bash
.\.venv\Scripts\python manage.py createsuperuser
```

7. **Ejecutar servidor**
```bash
.\.venv\Scripts\python manage.py runserver
```

## Estructura del Proyecto

```
servicios_site/
├── core/                    # App principal con auditoría
├── catalog/                 # Tipos de cliente, servicio, método pago
├── clients/                 # Gestión de clientes
├── staff/                   # Gestión de técnicos
├── assets/                  # Gestión de equipos
├── services/                # Gestión de servicios
├── payments/                # Gestión de pagos
├── messaging/               # Consultas cliente-técnico
├── templates/               # Templates HTML
├── static/                  # Archivos estáticos CSS
├── fixtures/                # Datos iniciales
└── backups/                 # Backups de base de datos
```

## Configuración

### Grupos de Usuario
El sistema crea automáticamente tres grupos:
- **Admin**: Acceso total al sistema
- **Tecnico**: Gestión de servicios asignados
- **Cliente**: Consulta de sus servicios

### Configuración Regional
- Idioma: Español (es)
- Zona horaria: America/La_Paz
- Email backend: Console (para desarrollo)

## Flujo Típico de Uso

### 1. Configuración Inicial
1. Crear superusuario: `python manage.py createsuperuser`
2. Acceder a `/admin/` para configurar grupos y usuarios
3. Asignar usuarios a grupos correspondientes

### 2. Gestión de Clientes
1. **Crear cliente activo**: `/clientes/create/`
   - Seleccionar tipo "Activo" para permitir servicios
2. **Ver clientes**: `/clientes/`
3. **Editar cliente**: `/clientes/{id}/update/`

### 3. Gestión de Equipos
1. **Registrar equipo**: `/admin/assets/equipo/add/`
   - Asociar a cliente activo
   - Especificar tipo, marca, modelo, problema

### 4. Gestión de Servicios
1. **Crear servicio**: `/servicios/create/`
   - Validación: cliente debe ser "Activo"
   - Asignar técnico
   - Seleccionar equipo y tipo de servicio
2. **Cambiar estados**: `/servicios/{id}/change-status/`
   - PENDIENTE → ASIGNADO → EN_PROCESO → FINALIZADO
3. **Cerrar servicio**: `/servicios/{id}/close/`

### 5. Gestión de Pagos
1. **Registrar pago**: `/pagos/create/`
   - Seleccionar servicio finalizado
   - Especificar método y monto
   - Estado automático: PAGADO si COMPLETADO

### 6. Consultas Cliente-Técnico
1. **Crear consulta**: `/consultas/create/`
2. **Responder consulta**: `/consultas/{id}/respond/`

## Reportes

### Servicios
- **URL**: `/reportes/servicios/`
- **Filtros**: Estado, fecha, técnico
- **Métricas**: Total servicios, distribución por estado

### Ingresos
- **URL**: `/reportes/ingresos/`
- **Filtros**: Fecha, método de pago
- **Métricas**: Total ingresos, distribución por método

### Desempeño de Técnicos
- **URL**: `/reportes/tecnico-desempeno/`
- **Métricas**: Cantidad servicios, promedio días PENDIENTE→PAGADO

## Comandos de Gestión

### Backup de Base de Datos
```bash
.\.venv\Scripts\python manage.py backup_sqlite
```
- Crea backup en `backups/servicios_{fecha}.sqlite3`
- **Cron semanal recomendado**: `0 2 * * 0 python manage.py backup_sqlite`

### Cargar Datos Iniciales
```bash
.\.venv\Scripts\python manage.py loaddata fixtures/catalog_initial.json
```

## Archivos de Configuración

### requirements.txt
Archivo con las dependencias del proyecto:
- Django 5.x (framework principal)
- Comentarios para dependencias opcionales de desarrollo y producción

### .gitignore
Configurado para excluir:
- Archivos de Python compilados (`__pycache__/`, `*.pyc`)
- Base de datos SQLite (`db.sqlite3`)
- Archivos de entorno virtual (`.venv/`, `venv/`)
- Backups de base de datos (`backups/`)
- Archivos del IDE y sistema operativo

## Características Técnicas

### Auditoría
- **Modelo**: `ActionLog` en app `core`
- **Acciones**: CREATE, UPDATE, DELETE, STATE, LOGIN
- **Campos**: usuario, tabla, record_id, before/after, notas
- **Índices**: Optimizados para consultas por tabla y fecha

### Notificaciones
- **Señal**: `post_save` en modelo `Servicio`
- **Salida**: Console (print) para cambios de estado
- **Configuración**: `EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'`

### Permisos por Vistas
- **Cliente**: Ver sus servicios/pagos/consultas, crear consultas
- **Técnico**: Ver servicios asignados, cambiar estados, responder consultas
- **Admin**: CRUD total y reportes

### Templates y CSS
- **Base**: `templates/base.html` con navbar responsivo
- **CSS**: Grid/flexbox básico en `static/base.css`
- **Mensajes**: Sistema de mensajes Django integrado

## URLs Principales

- **Home**: `/`
- **Admin**: `/admin/`
- **Clientes**: `/clientes/`
- **Servicios**: `/servicios/`
- **Pagos**: `/pagos/`
- **Consultas**: `/consultas/`
- **Reportes**: `/reportes/servicios/`, `/reportes/ingresos/`, `/reportes/tecnico-desempeno/`

## Desarrollo

### Estructura de Apps
Cada app contiene:
- `models.py`: Modelos con `TimeStampedModel`
- `admin.py`: Configuración de admin con `list_display`, `search_fields`, `list_filter`
- `views.py`: Vistas CRUD con permisos
- `urls.py`: Patrones de URL
- `migrations/`: Migraciones de base de datos

### Base de Datos
- **Motor**: SQLite (desarrollo)
- **Archivo**: `db.sqlite3`
- **Backups**: Carpeta `backups/` con timestamp

## Solución de Problemas

### Error de Migraciones
Si hay conflictos de migraciones:
```bash
# Eliminar migraciones problemáticas
Remove-Item -Recurse -Force core\migrations
New-Item -ItemType Directory -Path core\migrations
New-Item -ItemType File -Path core\migrations\__init__.py

# Recrear migraciones
.\.venv\Scripts\python manage.py makemigrations
.\.venv\Scripts\python manage.py migrate
```

### Error de Permisos
Verificar que los usuarios estén asignados a los grupos correctos en `/admin/auth/group/`

### Error de Templates
Verificar que `TEMPLATES` en `settings.py` incluya `BASE_DIR / 'templates'`

## Producción

Para producción, considerar:
1. Cambiar `DEBUG = False`
2. Configurar `ALLOWED_HOSTS`
3. Usar base de datos PostgreSQL/MySQL
4. Configurar `STATIC_ROOT` y `MEDIA_ROOT`
5. Configurar email backend real
6. Implementar HTTPS
7. Configurar backup automático con cron
8. Usar `pip install -r requirements.txt` para instalar dependencias
9. Configurar variables de entorno para `SECRET_KEY` y configuración sensible
