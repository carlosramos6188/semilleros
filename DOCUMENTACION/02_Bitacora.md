@"
# Bitácora de Desarrollo
## Sistema Integral de Gestión de Semilleros (SIGES)

---

## 1. Inicio del Proyecto

### Actividades realizadas

- Definición del proyecto Sistema Integral de Gestión de Semilleros (SIGES).
- Identificación de la necesidad de centralizar la gestión de los semilleros de investigación.
- Definición de los principales usuarios y roles del sistema.
- Selección de Django como framework para el desarrollo web.
- Selección de PostgreSQL como sistema gestor de base de datos.
- Configuración inicial del entorno de desarrollo.

### Resultado

Se estableció la estructura inicial del proyecto y las tecnologías principales que serían utilizadas durante el desarrollo.

---

# 2. Construcción de la Estructura del Sistema

### Actividades realizadas

- Creación del proyecto Django.
- Creación y organización de las aplicaciones del sistema.
- Configuración de las rutas principales.
- Configuración de las plantillas.
- Organización de archivos estáticos.
- Organización de archivos multimedia.
- Configuración del modelo de usuario personalizado.
- Configuración de la conexión con PostgreSQL.

### Aplicaciones desarrolladas

- `users`
- `academico`
- `semilleros_app`
- `solicitudes`
- `convocatorias`
- `proyectos`
- `documentos`
- `reportes`
- `auditoria`
- `notificaciones`
- `importaciones`

### Resultado

Se obtuvo una arquitectura modular que permite separar las diferentes responsabilidades funcionales del sistema.

---

# 3. Implementación de Usuarios y Roles

### Actividades realizadas

- Implementación del modelo de usuario personalizado.
- Implementación del sistema de autenticación.
- Desarrollo del registro de estudiantes.
- Implementación del inicio de sesión.
- Implementación del cierre de sesión.
- Implementación de roles.
- Implementación de restricciones de acceso.
- Desarrollo de la administración de usuarios.
- Implementación de activación y desactivación de usuarios.
- Desarrollo del perfil del usuario.

### Resultado

Se estableció el sistema de autenticación y autorización que permite controlar el acceso a las diferentes funcionalidades según el rol del usuario.

---

# 4. Desarrollo del Módulo de Semilleros

### Actividades realizadas

- Creación del modelo de semillero.
- Desarrollo del listado de semilleros.
- Desarrollo del detalle de cada semillero.
- Implementación de creación de semilleros.
- Implementación de edición de semilleros.
- Implementación de eliminación de semilleros.
- Asociación de coordinadores.
- Implementación de búsqueda.
- Implementación de filtros.
- Protección de las operaciones administrativas mediante roles.

### Resultado

Se implementó el módulo de administración de semilleros con operaciones CRUD y control de acceso para usuarios autorizados.

---

# 5. Desarrollo del Módulo de Solicitudes

### Actividades realizadas

- Implementación de las solicitudes de inscripción.
- Validación de las inscripciones realizadas por los estudiantes.
- Consulta del estado de las solicitudes.
- Desarrollo del módulo de gestión de solicitudes.
- Implementación de aprobación de solicitudes.
- Implementación de rechazo de solicitudes.
- Validación del estado de las inscripciones.
- Implementación de carga de documentos asociados a la inscripción.
- Implementación de aprobación y rechazo de documentos.
- Implementación del proceso de oficialización de la inscripción.

### Resultado

Se desarrolló el flujo de inscripción y gestión de solicitudes, permitiendo administrar el proceso desde la solicitud inicial hasta su correspondiente estado.

---

# 6. Dashboard y Perfiles

### Actividades realizadas

- Desarrollo del Dashboard del estudiante.
- Desarrollo del Dashboard del coordinador.
- Desarrollo del Dashboard del docente.
- Implementación de indicadores estadísticos para el coordinador.
- Implementación de accesos rápidos.
- Implementación de sección de actividad reciente.
- Desarrollo del módulo de perfil.
- Consulta de solicitudes realizadas por el estudiante.

### Resultado

Se desarrollaron interfaces diferenciadas de acuerdo con las funciones y permisos de cada tipo de usuario.

---

# 7. Administración de Usuarios

### Actividades realizadas

- Desarrollo del módulo administrativo de usuarios.
- Implementación de creación de usuarios.
- Implementación de edición de usuarios.
- Implementación de activación y desactivación.
- Implementación de protección para impedir la desactivación del propio usuario coordinador.
- Desarrollo de formularios reutilizables.
- Implementación de restricciones de acceso.

### Resultado

El coordinador puede administrar las cuentas de usuario directamente desde la aplicación.

---

# 8. Gestión de Convocatorias

### Actividades realizadas

- Desarrollo del modelo de convocatorias.
- Creación del formulario de convocatorias.
- Implementación de creación de convocatorias.
- Implementación de edición de convocatorias.
- Implementación de eliminación de convocatorias.
- Implementación del cambio de estado de las convocatorias.
- Integración de las convocatorias con el proceso de inscripción.

### Resultado

Se implementó el módulo administrativo para gestionar las convocatorias relacionadas con los procesos de inscripción a los semilleros.

---

# 9. Gestión Documental

### Actividades realizadas

- Implementación del módulo de documentos.
- Desarrollo de generación de documentos institucionales.
- Implementación de la generación del formato `F_IV_002`.
- Integración de documentos con las inscripciones.
- Gestión de documentos firmados.
- Organización del almacenamiento de archivos multimedia.

### Resultado

Se incorporó la gestión de documentos asociados al proceso de inscripción de estudiantes.

---

# 10. Notificaciones

### Actividades realizadas

- Desarrollo del módulo de notificaciones.
- Implementación del listado de notificaciones.
- Implementación del marcado de notificaciones como leídas.
- Integración de las notificaciones con diferentes procesos del sistema.

### Resultado

Los usuarios pueden recibir y consultar notificaciones relacionadas con las actividades realizadas dentro de la plataforma.

---

# 11. Auditoría

### Actividades realizadas

- Creación del módulo de auditoría.
- Registro de acciones realizadas dentro del sistema.
- Desarrollo de la consulta de registros de auditoría.
- Integración del registro de acciones con los procesos administrativos.

### Resultado

Se incorporó un mecanismo para mantener trazabilidad sobre las acciones realizadas en el sistema.

---

# 12. Reportes

### Actividades realizadas

- Desarrollo del módulo de reportes.
- Implementación del reporte de estudiantes por semillero.
- Implementación del reporte de semilleros por facultad.
- Implementación del reporte de inscripciones por convocatoria.
- Implementación del reporte de docentes y estudiantes.
- Generación de reportes en PDF.
- Exportación de información a Excel.

### Resultado

Se incorporaron herramientas para consultar y exportar información relevante para la gestión administrativa y académica.

---

# 13. Importación de Información

### Actividades realizadas

- Creación del módulo de importaciones.
- Definición de las estructuras necesarias para registrar procesos de importación.
- Implementación de modelos relacionados con las importaciones.
- Registro del detalle de los procesos de importación.

### Resultado

Se estableció la estructura necesaria para gestionar procesos de carga e importación de información.

---

# 14. Interfaz y Experiencia de Usuario

### Actividades realizadas

- Separación de estilos CSS por módulos.
- Separación de funcionalidades JavaScript.
- Creación de componentes reutilizables.
- Desarrollo de una interfaz con identidad visual institucional.
- Rediseño del Dashboard del Coordinador.
- Implementación de tarjetas estadísticas.
- Implementación de accesos rápidos.
- Optimización de estilos globales.
- Adaptación de las interfaces para dispositivos móviles.

### Resultado

Se obtuvo una interfaz organizada, consistente y adaptable a diferentes tamaños de pantalla.

---

# 15. Base de Datos PostgreSQL

### Actividades realizadas

- Configuración de PostgreSQL.
- Creación de la base de datos `SIGES`.
- Configuración de la conexión desde Django.
- Creación de migraciones.
- Aplicación de migraciones.
- Verificación de las tablas del sistema.
- Generación de un respaldo de la base de datos mediante `pg_dump`.

### Resultado

Se obtuvo una base de datos PostgreSQL funcional y un respaldo que permite recuperar la información del sistema en otro entorno.

---

# 16. Gestión del Código Fuente

### Actividades realizadas

- Inicialización del repositorio Git.
- Creación del archivo `.gitignore`.
- Organización del código fuente.
- Creación del repositorio remoto.
- Publicación del proyecto en GitHub.
- Creación del primer commit.
- Incorporación del archivo `requirements.txt`.
- Configuración del seguimiento de la rama principal.

### Resultado

El código fuente quedó organizado mediante control de versiones y disponible en un repositorio remoto.

---

# 17. Preparación para Instalación en Otro Equipo

### Actividades realizadas

- Identificación de las dependencias necesarias.
- Generación del archivo `requirements.txt`.
- Generación del respaldo `SIGES_backup.backup`.
- Verificación de las migraciones.
- Verificación de la configuración mediante `python manage.py check`.
- Organización de la documentación técnica.

### Resultado

El proyecto cuenta con los elementos principales necesarios para ser trasladado a otro equipo y posteriormente preparado para su instalación en un servidor institucional.

---

# 18. Estado Actual del Proyecto

El sistema se encuentra funcional y en proceso de consolidación de su documentación técnica.

Las funcionalidades principales han sido implementadas y verificadas durante el desarrollo.

Actualmente se trabaja en:

- Consolidación de la documentación.
- Organización técnica del proyecto.
- Preparación de los elementos necesarios para la entrega.
- Preparación para una futura instalación en infraestructura institucional.

---

# 19. Consideraciones sobre el Despliegue

El desarrollo del sistema contempla su futura utilización dentro de la institución universitaria.

El despliegue definitivo en el servidor institucional no será realizado directamente por el equipo de desarrollo.

La instalación y configuración de la infraestructura de producción corresponderá al personal técnico encargado de los servidores y servicios tecnológicos de la institución.

El equipo de desarrollo proporcionará el código fuente, dependencias, respaldo de base de datos y documentación necesaria para facilitar dicho proceso.

---

## Estado de la Bitácora

**Documento:** Bitácora de Desarrollo  
**Proyecto:** Sistema Integral de Gestión de Semilleros (SIGES)  
**Versión:** 1.0  
**Estado:** En construcción  
**Última actualización:** Agosto de 2026
"@ | Set-Content .\DOCUMENTACION\02_Bitacora.md -Encoding UTF8