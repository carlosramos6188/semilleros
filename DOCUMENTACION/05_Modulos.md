@"
# Documentación de Módulos
## Sistema Integral de Gestión de Semilleros (SIGES)

---

# 1. Introducción

El Sistema Integral de Gestión de Semilleros (SIGES) está organizado en diferentes módulos funcionales que permiten gestionar de manera centralizada los procesos relacionados con los semilleros de investigación.

Cada módulo cumple una función específica y se encuentra implementado mediante aplicaciones independientes dentro del proyecto Django.

Esta organización permite separar las responsabilidades del sistema y facilitar su mantenimiento y evolución.

---

# 2. Arquitectura Funcional

Los principales módulos identificados en el proyecto son:

- Usuarios y autenticación.
- Información académica.
- Gestión de semilleros.
- Gestión de solicitudes e inscripciones.
- Convocatorias.
- Proyectos de investigación.
- Gestión documental.
- Notificaciones.
- Reportes.
- Auditoría.
- Importaciones.

---

# 3. Módulo de Usuarios

**Aplicación Django:** `users`

## Descripción

Este módulo administra los usuarios que utilizan el sistema y controla la autenticación y los diferentes roles.

## Funcionalidades

- Registro de estudiantes.
- Administración de usuarios.
- Creación de usuarios.
- Edición de usuarios.
- Activación y desactivación de usuarios.
- Gestión de roles.
- Inicio de sesión.
- Cierre de sesión.
- Control de acceso según rol.

## Vistas principales

- `administrar_usuarios()`
- `crear_usuario()`
- `editar_usuario()`
- `cambiar_estado_usuario()`
- `registro_estudiante()`

## Roles utilizados

- Estudiante.
- Docente.
- Coordinador.

---

# 4. Módulo Académico

**Aplicación Django:** `academico`

## Descripción

Este módulo contiene las entidades relacionadas con la estructura académica de la institución.

## Componentes principales

- Facultades.
- Programas académicos.

## Modelo principal

- `Programa`

La información académica es utilizada por otros módulos para relacionar usuarios y semilleros con la estructura institucional.

---

# 5. Módulo de Semilleros

**Aplicación Django:** `semilleros_app`

## Descripción

Permite administrar los semilleros de investigación registrados en el sistema.

El módulo cuenta con funciones administrativas para el Coordinador y funciones de consulta para los usuarios autorizados.

## Funcionalidades

- Consultar semilleros.
- Visualizar el detalle de un semillero.
- Crear semilleros.
- Editar semilleros.
- Eliminar semilleros.
- Gestionar coordinadores.
- Buscar semilleros.
- Controlar el acceso a las funciones administrativas.

## Vistas principales

- `administrar_semilleros()`
- `crear_semillero()`
- `editar_semillero()`
- `eliminar_semillero()`
- `detalle_semillero()`

## Seguridad

Las operaciones administrativas están protegidas para permitir su ejecución únicamente a usuarios con permisos de Coordinador.

---

# 6. Módulo de Solicitudes e Inscripciones

**Aplicación Django:** `solicitudes`

## Descripción

Gestiona el proceso mediante el cual los estudiantes solicitan su ingreso a los semilleros de investigación.

## Funcionalidades

- Consultar semilleros disponibles.
- Consultar detalle de semilleros.
- Realizar solicitudes de inscripción.
- Consultar solicitudes.
- Gestionar solicitudes.
- Aprobar solicitudes.
- Rechazar solicitudes.
- Cargar documento firmado.
- Aprobar documento firmado.
- Rechazar documento firmado.
- Oficializar la inscripción.
- Consultar estudiantes pertenecientes a un semillero.

## Vistas principales

- `dashboard()`
- `detalle_semillero()`
- `inscribirse()`
- `gestionar_inscripciones()`
- `aprobar()`
- `rechazar()`
- `cargar_documento_firmado()`
- `aprobar_documento()`
- `rechazar_documento()`
- `oficializar_inscripcion()`
- `dashboard_coordinador()`
- `perfil()`
- `dashboard_docente()`
- `estudiantes_semillero()`

## Estados

Las solicitudes utilizan estados que permiten identificar la situación de cada inscripción.

Entre los procesos implementados se encuentran:

- Pendiente.
- Aceptada.
- Rechazada.

El sistema también contempla el proceso posterior relacionado con el documento firmado y la oficialización de la inscripción.

---

# 7. Módulo de Convocatorias

**Aplicación Django:** `convocatorias`

## Descripción

Permite administrar las convocatorias relacionadas con los procesos de inscripción y participación en los semilleros.

## Funcionalidades

- Consultar convocatorias.
- Crear convocatorias.
- Editar convocatorias.
- Eliminar convocatorias.
- Cambiar el estado de una convocatoria.
- Administrar las convocatorias desde el panel correspondiente.

## Vistas principales

- `administrar_convocatorias()`
- `crear_convocatoria()`
- `editar_convocatoria()`
- `eliminar_convocatoria()`
- `cambiar_estado_convocatoria()`

---

# 8. Módulo de Proyectos de Investigación

**Aplicación Django:** `proyectos`

## Descripción

Este módulo contiene las estructuras relacionadas con los proyectos de investigación y sus integrantes.

## Componentes principales

- Proyectos.
- Integrantes de proyectos.

## Modelos relacionados

- `Proyecto`
- `ProyectoIntegrante`

El módulo permite estructurar la información necesaria para relacionar proyectos de investigación con sus participantes.

---

# 9. Módulo de Gestión Documental

**Aplicación Django:** `documentos`

## Descripción

Este módulo administra la generación de documentos asociados a los procesos de inscripción.

## Funcionalidades

- Determinar el estado de aceptación.
- Generar documentos de inscripción.
- Generar el formato institucional correspondiente.
- Procesar información de las inscripciones para generar documentos.

## Componentes

El proyecto incluye una plantilla documental:

`F_IV_002.docx`

Esta plantilla se utiliza como base para la generación de documentación relacionada con el proceso de inscripción.

---

# 10. Módulo de Notificaciones

**Aplicación Django:** `notificaciones`

## Descripción

Permite gestionar las notificaciones generadas por el sistema para los usuarios.

## Funcionalidades

- Consultar notificaciones.
- Marcar notificaciones como leídas.
- Mostrar información de notificaciones en la interfaz.
- Asociar notificaciones con usuarios relacionados.

## Vistas principales

- `lista_notificaciones()`
- `marcar_leida()`

---

# 11. Módulo de Reportes

**Aplicación Django:** `reportes`

## Descripción

Permite generar consultas y reportes relacionados con la información almacenada en el sistema.

## Funcionalidades

- Consultar reportes.
- Generar reporte de estudiantes por semillero.
- Exportar información a PDF.
- Exportar información a Excel.
- Generar reporte de semilleros por facultad.
- Generar reporte de inscripciones por convocatoria.
- Generar reporte de docentes con estudiantes.

## Vistas principales

- `index_reportes()`
- `reporte_estudiantes_semillero()`
- `exportar_pdf_estudiantes()`
- `exportar_excel_estudiantes()`
- `reporte_semilleros_facultad()`
- `reporte_inscripciones_convocatoria()`
- `reporte_docentes_mas_estudiantes()`

## Tecnologías utilizadas

Para la generación de reportes se utilizan herramientas como:

- ReportLab para documentos PDF.
- OpenPyXL para archivos Excel.

---

# 12. Módulo de Auditoría

**Aplicación Django:** `auditoria`

## Descripción

Registra acciones relevantes realizadas dentro del sistema con el objetivo de mantener trazabilidad de las operaciones.

## Funcionalidades

- Registrar acciones.
- Consultar registros de auditoría.
- Mantener información histórica de operaciones relevantes.

## Componentes principales

- `Auditoria`
- Servicio de registro de acciones.
- Vista de consulta de auditoría.

## Vista principal

- `lista_auditoria()`

---

# 13. Módulo de Importaciones

**Aplicación Django:** `importaciones`

## Descripción

Este módulo contiene la estructura necesaria para gestionar procesos de importación de información.

## Componentes principales

- Importación.
- Detalle de importación.

## Modelos relacionados

- `Importacion`
- `DetalleImportacion`

Estos componentes permiten registrar información relacionada con los procesos de carga o importación de datos.

---

# 14. Paneles Según Rol

El sistema presenta diferentes interfaces dependiendo del rol del usuario.

---

## 14.1 Estudiante

El estudiante puede:

- Iniciar sesión.
- Consultar semilleros.
- Consultar información detallada.
- Solicitar inscripción.
- Consultar sus solicitudes.
- Consultar el estado de sus procesos.
- Cargar documentación cuando corresponda.
- Consultar su perfil.
- Recibir notificaciones.

---

## 14.2 Docente

El docente dispone de funcionalidades relacionadas con la consulta y gestión de información de los semilleros en los que participa.

Entre las funcionalidades contempladas se encuentra:

- Dashboard del docente.
- Consulta de estudiantes pertenecientes a semilleros.

---

## 14.3 Coordinador

El Coordinador posee las principales funciones administrativas del sistema.

Puede:

- Administrar usuarios.
- Crear usuarios.
- Editar usuarios.
- Activar y desactivar usuarios.
- Administrar semilleros.
- Crear semilleros.
- Editar semilleros.
- Eliminar semilleros.
- Gestionar coordinadores.
- Gestionar solicitudes.
- Aprobar solicitudes.
- Rechazar solicitudes.
- Gestionar documentación.
- Administrar convocatorias.
- Consultar auditoría.
- Consultar reportes.
- Acceder al Dashboard del Coordinador.

---

# 15. Seguridad y Control de Acceso

El sistema implementa mecanismos de control de acceso mediante autenticación y validación de roles.

Las operaciones administrativas están restringidas según el tipo de usuario.

Se utilizan mecanismos propios de Django y decoradores personalizados para controlar el acceso a determinadas funciones.

Entre los componentes de seguridad utilizados se encuentran:

- Autenticación de usuarios.
- Usuarios personalizados.
- Roles.
- Decoradores de autorización.
- Protección de vistas.
- Protección de formularios mediante mecanismos de Django.
- Restricción de operaciones administrativas.

---

# 16. Organización de las Aplicaciones

La estructura funcional del proyecto se encuentra distribuida de la siguiente manera:

| Aplicación | Responsabilidad |
|---|---|
| `users` | Usuarios, autenticación y roles |
| `academico` | Información académica |
| `semilleros_app` | Gestión de semilleros |
| `solicitudes` | Inscripciones y solicitudes |
| `convocatorias` | Gestión de convocatorias |
| `proyectos` | Proyectos de investigación |
| `documentos` | Gestión documental |
| `notificaciones` | Notificaciones |
| `reportes` | Reportes y exportaciones |
| `auditoria` | Trazabilidad y auditoría |
| `importaciones` | Procesos de importación |

---

# 17. Integración Entre Módulos

Los módulos no funcionan de manera aislada. Se encuentran relacionados mediante los modelos y relaciones de la base de datos.

Por ejemplo:

1. El usuario se registra o es creado por un administrador.
2. El estudiante consulta los semilleros disponibles.
3. El estudiante realiza una solicitud de inscripción.
4. El Coordinador consulta y gestiona la solicitud.
5. La solicitud puede ser aprobada o rechazada.
6. Cuando corresponde, se gestiona el documento firmado.
7. El proceso puede finalizar con la oficialización de la inscripción.
8. El sistema puede generar notificaciones relacionadas con las acciones realizadas.
9. Las operaciones relevantes pueden quedar registradas en auditoría.
10. La información almacenada puede utilizarse posteriormente para generar reportes.

---

# 18. Estado de los Módulos

Los módulos registrados en este documento corresponden a la estructura actualmente implementada en el proyecto.

El sistema se encuentra funcional y continúa en proceso de documentación y preparación para una futura implementación en infraestructura institucional.

---

# 19. Estado del Documento

**Documento:** Documentación de Módulos

**Proyecto:** Sistema Integral de Gestión de Semilleros (SIGES)

**Versión del documento:** 1.0

**Estado:** En actualización continua

**Última actualización:** Agosto de 2026
"@ | Set-Content .\DOCUMENTACION\05_Modulos.md -Encoding UTF8