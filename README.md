# Sistema Integral de Gestión de Semilleros (SIGES)

## 1. Descripción del proyecto

El Sistema Integral de Gestión de Semilleros (SIGES) es una aplicación web desarrollada para apoyar la gestión de los semilleros de investigación de una institución de educación superior.

El sistema centraliza procesos relacionados con la administración de usuarios, semilleros, convocatorias, solicitudes de inscripción, proyectos de investigación, documentación, notificaciones, auditoría y generación de reportes.

SIGES está diseñado como una solución institucional y puede ser desplegado posteriormente en la infraestructura tecnológica de la universidad.

---

## 2. Objetivo

Desarrollar una plataforma web que permita gestionar de manera organizada y centralizada los procesos relacionados con los semilleros de investigación, facilitando la interacción entre estudiantes, docentes y coordinadores.

---

## 3. Funcionalidades principales

### Gestión de usuarios

- Registro de estudiantes.
- Creación de usuarios.
- Edición de usuarios.
- Activación y desactivación de usuarios.
- Gestión de roles.
- Autenticación.

### Gestión de semilleros

- Consulta de semilleros.
- Visualización del detalle.
- Creación de semilleros.
- Edición de semilleros.
- Eliminación de semilleros.
- Gestión de coordinadores.
- Búsqueda de semilleros.

### Solicitudes e inscripciones

- Solicitud de inscripción.
- Consulta de solicitudes.
- Aprobación de solicitudes.
- Rechazo de solicitudes.
- Carga de documentos firmados.
- Revisión de documentación.
- Oficialización de inscripciones.

### Convocatorias

- Creación de convocatorias.
- Edición de convocatorias.
- Eliminación de convocatorias.
- Cambio de estado.
- Administración de convocatorias.

### Proyectos de investigación

- Gestión de proyectos.
- Gestión de integrantes de proyectos.

### Gestión documental

- Generación de documentos relacionados con las inscripciones.
- Utilización de plantillas institucionales.
- Generación del formato F_IV_002.

### Notificaciones

- Consulta de notificaciones.
- Marcado de notificaciones como leídas.

### Reportes

- Reporte de estudiantes por semillero.
- Reporte de semilleros por facultad.
- Reporte de inscripciones por convocatoria.
- Reporte de docentes con estudiantes.
- Exportación a PDF.
- Exportación a Excel.

### Auditoría

- Registro de acciones relevantes.
- Consulta del historial de acciones.
- Trazabilidad de operaciones.

### Importaciones

- Registro de procesos de importación.
- Registro del detalle de las importaciones.

---

## 4. Roles del sistema

### Estudiante

Puede consultar los semilleros disponibles, realizar solicitudes de inscripción, consultar el estado de sus procesos, gestionar documentación cuando corresponda y consultar sus notificaciones y perfil.

### Docente

Cuenta con funcionalidades relacionadas con la consulta y participación en los semilleros.

### Coordinador

Dispone de las principales funciones administrativas del sistema, incluyendo la gestión de usuarios, semilleros, solicitudes, convocatorias, documentación, reportes y auditoría.

---

## 5. Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python | Lenguaje de programación |
| Django 6.0.4 | Framework web |
| PostgreSQL | Sistema gestor de base de datos |
| Psycopg | Conexión entre Python y PostgreSQL |
| HTML5 | Estructura de las interfaces |
| CSS3 | Diseño y estilos |
| JavaScript | Funcionalidades del frontend |
| OpenPyXL | Generación de Excel |
| ReportLab | Generación de PDF |
| Python-docx | Generación de documentos |
| Git | Control de versiones |
| GitHub | Repositorio remoto |

---

## 6. Requisitos

Para ejecutar el proyecto se requiere:

- Python.
- PostgreSQL.
- Git.
- Acceso al repositorio.
- Un sistema operativo compatible.

Se recomienda utilizar un entorno virtual de Python.

---

## 7. Clonar el proyecto

```bash
git clone https://github.com/carlosramos6188/semilleros.git
cd semilleros