@"
# Documentación de la Base de Datos
## Sistema Integral de Gestión de Semilleros (SIGES)

---

# 1. Información General

El Sistema Integral de Gestión de Semilleros (SIGES) utiliza PostgreSQL como sistema gestor de bases de datos relacional.

La base de datos almacena la información necesaria para gestionar usuarios, estudiantes, docentes, semilleros de investigación, inscripciones, convocatorias, proyectos, productos de investigación, notificaciones, auditoría e información académica.

### Sistema Gestor de Base de Datos

**PostgreSQL**

### Base de datos utilizada

**SIGES**

### Motor de conexión utilizado por Django

**PostgreSQL**

### Adaptador de Python

**psycopg**

### Host de desarrollo

`localhost`

### Puerto

`5432`

---

# 2. Configuración de Django

La conexión entre Django y PostgreSQL se encuentra configurada mediante el sistema `DATABASES` del proyecto.

La configuración utilizada durante el desarrollo establece:

- Motor: PostgreSQL.
- Nombre de la base de datos: SIGES.
- Usuario: postgres.
- Servidor: localhost.
- Puerto: 5432.

Las credenciales utilizadas para la conexión no deben exponerse públicamente en el repositorio.

Para un despliegue en servidor se recomienda utilizar variables de entorno o un mecanismo seguro de gestión de credenciales.

---

# 3. Modelo de Datos

La base de datos está estructurada mediante diferentes entidades relacionadas entre sí.

Las principales áreas funcionales son:

- Gestión de usuarios.
- Información académica.
- Gestión de semilleros.
- Gestión de inscripciones.
- Convocatorias.
- Proyectos de investigación.
- Productos de investigación.
- Notificaciones.
- Auditoría.
- Importaciones.
- Gestión documental.

---

# 4. Tablas de la Base de Datos

Durante el desarrollo se identificaron las siguientes tablas principales:

## 4.1 Gestión de usuarios

### `usuario`

Almacena la información principal de los usuarios del sistema.

### `rol`

Contiene los roles disponibles dentro del sistema.

### `estudiante`

Almacena información relacionada con los estudiantes.

### `docente`

Almacena información relacionada con los docentes.

---

## 4.2 Información académica

### `facultad`

Almacena las facultades asociadas a la institución.

### `programa`

Almacena los programas académicos.

---

## 4.3 Gestión de semilleros

### `semillero`

Contiene la información de los semilleros de investigación registrados en el sistema.

### `semillero_coordinador`

Tabla de relación entre semilleros y usuarios que cumplen funciones de coordinación.

### `estado_semillero`

Contiene los estados utilizados para controlar el ciclo de vida de los semilleros.

### `historial_estado_semillero`

Registra cambios realizados sobre el estado de los semilleros.

---

## 4.4 Gestión de semilleristas e inscripciones

### `semillerista`

Contiene información relacionada con los estudiantes que participan en semilleros.

### `inscripcion_semillero`

Registra las solicitudes de inscripción realizadas por los estudiantes.

### `estado_inscripcion`

Contiene los estados posibles de una inscripción.

### `historial_estado_semillerista`

Permite mantener un historial relacionado con los cambios de estado de los semilleristas.

### `causa_salida`

Contiene las causas utilizadas para registrar la salida de un semillerista.

---

## 4.5 Convocatorias

### `convocatoria`

Almacena las convocatorias disponibles para los procesos de inscripción y participación en los semilleros.

---

## 4.6 Proyectos de investigación

### `proyecto`

Almacena información correspondiente a proyectos de investigación.

### `proyecto_integrante`

Establece la relación entre proyectos y sus integrantes.

---

## 4.7 Productos de investigación

### `tipo_producto`

Define los tipos de productos de investigación registrados en el sistema.

### `subtipo_producto`

Permite clasificar los productos dentro de categorías más específicas.

### `producto_investigacion`

Almacena los productos de investigación generados.

### `producto_autor`

Establece la relación entre los productos de investigación y sus autores.

---

## 4.8 Notificaciones

### `notificacion`

Almacena las notificaciones generadas por el sistema para los usuarios.

---

## 4.9 Auditoría

### `auditoria`

Registra acciones relevantes realizadas dentro del sistema, permitiendo mantener trazabilidad sobre las operaciones.

---

## 4.10 Importaciones

### `importacion`

Registra procesos de importación de información.

### `detalle_importacion`

Almacena información detallada relacionada con cada proceso de importación.

---

## 4.11 Tablas propias de Django

Django también genera tablas necesarias para el funcionamiento interno del framework.

Entre ellas se encuentran:

- `django_migrations`
- `django_session`
- `django_admin_log`
- `auth_group`
- `auth_group_permissions`
- `auth_permission`
- `django_content_type`

Estas tablas son utilizadas por diferentes componentes internos de Django, como autenticación, permisos, sesiones y administración.

---

# 5. Relaciones Principales

El modelo de datos establece diferentes relaciones entre las entidades.

Entre las principales se encuentran:

- Un usuario puede estar asociado con un rol.
- Un estudiante puede realizar inscripciones a semilleros.
- Un semillero puede tener uno o varios coordinadores.
- Una inscripción pertenece a un estudiante y a un semillero.
- Una inscripción posee un estado.
- Un semillero puede estar asociado con una facultad y un programa académico.
- Un proyecto puede tener varios integrantes.
- Un producto de investigación puede tener varios autores.
- Los usuarios pueden recibir notificaciones.
- Las acciones importantes realizadas dentro del sistema pueden registrarse en auditoría.

Las relaciones específicas son implementadas mediante las claves primarias, claves foráneas y tablas intermedias definidas en los modelos de Django.

---

# 6. Migraciones

El proyecto utiliza el sistema de migraciones de Django para controlar la estructura de la base de datos.

Las migraciones se encuentran distribuidas dentro de las aplicaciones del proyecto.

Entre las aplicaciones que poseen migraciones se encuentran:

- `academico`
- `auditoria`
- `convocatorias`
- `importaciones`
- `notificaciones`
- `proyectos`
- `semilleros_app`
- `solicitudes`
- `users`

Las migraciones permiten crear y modificar la estructura de las tablas de forma controlada.

---

# 7. Estado de las Migraciones

Durante la verificación del proyecto se ejecutó:

`python manage.py showmigrations`

Las migraciones disponibles se encontraron aplicadas correctamente.

Las aplicaciones principales presentan sus migraciones marcadas como:

`[X]`

Esto indica que las migraciones correspondientes se encuentran aplicadas en la base de datos utilizada durante el desarrollo.

---

# 8. Respaldo de la Base de Datos

Se realizó un respaldo de la base de datos PostgreSQL utilizando la herramienta `pg_dump`.

### Archivo generado

`SIGES_backup.backup`

### Formato

Custom PostgreSQL (`-F c`)

### Tamaño aproximado

128 KB

### Base de datos respaldada

`SIGES`

El archivo contiene la estructura y los datos necesarios para realizar una restauración de la base de datos en otro entorno PostgreSQL compatible.

---

# 9. Restauración

Para utilizar el sistema en otro equipo será necesario instalar PostgreSQL y crear o disponer de una base de datos destinada al proyecto.

El archivo de respaldo puede ser restaurado utilizando herramientas de PostgreSQL como `pg_restore` o mediante las opciones de restauración disponibles en pgAdmin.

La restauración debe realizarse antes de utilizar el sistema cuando se requiera conservar los datos existentes del entorno de desarrollo.

---

# 10. Seguridad de la Base de Datos

Las credenciales de acceso a PostgreSQL no deben almacenarse directamente en archivos que sean publicados en repositorios públicos.

Para un entorno de producción se recomienda:

- Utilizar variables de entorno.
- Utilizar contraseñas seguras.
- Crear un usuario específico para la aplicación.
- Evitar utilizar el usuario administrador `postgres` para la aplicación.
- Limitar los permisos del usuario de aplicación.
- Realizar copias de seguridad periódicas.
- Proteger el acceso al servidor de base de datos.

---

# 11. Base de Datos en el Entorno de Producción

El despliegue final del sistema será realizado por el personal responsable de infraestructura o administración de servidores de la institución.

Por lo tanto, la configuración definitiva del servidor PostgreSQL, credenciales de producción, políticas de seguridad, copias de respaldo y parámetros de infraestructura deberán ser establecidos en el entorno institucional.

La aplicación está preparada para utilizar PostgreSQL como sistema gestor de base de datos.

---

# 12. Consideraciones para un Nuevo Equipo

Para continuar el desarrollo del proyecto desde otro ordenador se deberá:

1. Instalar Python.
2. Clonar el repositorio del proyecto.
3. Crear un entorno virtual.
4. Instalar las dependencias de `requirements.txt`.
5. Instalar PostgreSQL.
6. Crear la base de datos `SIGES`.
7. Restaurar `SIGES_backup.backup` si se requiere conservar los datos actuales.
8. Configurar las credenciales de conexión.
9. Ejecutar las comprobaciones de Django.
10. Iniciar el servidor de desarrollo.

---

# 13. Comandos de Verificación

Para verificar la configuración del proyecto se pueden utilizar:

### Verificar configuración de Django

`python manage.py check`

### Consultar migraciones

`python manage.py showmigrations`

### Crear nuevas migraciones

`python manage.py makemigrations`

### Aplicar migraciones

`python manage.py migrate`

### Ejecutar el servidor de desarrollo

`python manage.py runserver`

---

# 14. Estado de la Base de Datos

**Sistema gestor:** PostgreSQL

**Base de datos:** SIGES

**Estado:** Funcional

**Respaldo:** Disponible

**Archivo de respaldo:** `SIGES_backup.backup`

**Migraciones:** Aplicadas correctamente

---

# 15. Observación

La documentación de este archivo describe la estructura y configuración utilizada durante el desarrollo del proyecto.

Los parámetros definitivos de producción deberán ser establecidos de acuerdo con la infraestructura y las políticas de seguridad de la institución donde será desplegado el sistema.

---

## Estado del documento

**Documento:** Documentación de la Base de Datos

**Proyecto:** Sistema Integral de Gestión de Semilleros (SIGES)

**Versión del documento:** 1.0

**Estado:** En actualización continua

**Última actualización:** Agosto de 2026
"@ | Set-Content .\DOCUMENTACION\04_BaseDatos.md -Encoding UTF8