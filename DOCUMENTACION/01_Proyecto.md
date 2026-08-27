# Sistema Integral de Gestión de Semilleros (SIGES)

## 1. Información General

**Nombre del proyecto:**  
Sistema Integral de Gestión de Semilleros (SIGES)

**Autores:**  
Carlos Andrés Ramos Peña  
Jose Tomas De Avila Guette

**Tipo de proyecto:**  
Aplicación web institucional

**Estado:**  
En desarrollo

**Framework:**  
Django 6.0.4

**Lenguaje principal:**  
Python

**Sistema Gestor de Base de Datos:**  
PostgreSQL

**Base de datos:**  
SIGES

**Frontend:**  
HTML5, CSS3 y JavaScript

**Editor de código utilizado:**  
Visual Studio Code

**Sistema operativo de desarrollo:**  
Windows 11

---

# 2. Descripción del Proyecto

El Sistema Integral de Gestión de Semilleros (SIGES) es una aplicación web orientada a apoyar la gestión administrativa y académica de los semilleros de investigación de una institución universitaria.

El sistema centraliza diferentes procesos relacionados con los semilleros de investigación, permitiendo administrar usuarios, roles, semilleros, convocatorias, solicitudes de inscripción, proyectos, documentos, notificaciones, reportes y registros de auditoría.

La plataforma está diseñada bajo una arquitectura basada en Django y utiliza PostgreSQL como sistema gestor de base de datos.

---

# 3. Objetivo General

Desarrollar un sistema web institucional que permita gestionar de manera centralizada, organizada y eficiente los procesos administrativos y académicos relacionados con los semilleros de investigación.

---

# 4. Objetivos Específicos

- Implementar un sistema de autenticación de usuarios.
- Gestionar diferentes roles de usuario.
- Administrar la información de los estudiantes y docentes.
- Gestionar los semilleros de investigación.
- Gestionar las convocatorias disponibles.
- Permitir a los estudiantes realizar solicitudes de inscripción.
- Permitir a los coordinadores gestionar las solicitudes de inscripción.
- Registrar los estados de las solicitudes.
- Gestionar documentación asociada al proceso de inscripción.
- Generar documentos institucionales.
- Implementar un sistema de notificaciones.
- Generar reportes de información.
- Registrar acciones mediante un módulo de auditoría.
- Facilitar la administración de la información académica relacionada con los semilleros.

---

# 5. Alcance del Sistema

El sistema contempla la gestión de los principales procesos relacionados con los semilleros de investigación.

Entre las funcionalidades desarrolladas se encuentran:

- Autenticación de usuarios.
- Registro de estudiantes.
- Gestión de roles.
- Gestión de usuarios.
- Gestión de semilleros.
- Consulta detallada de semilleros.
- Inscripción de estudiantes.
- Gestión y seguimiento de solicitudes.
- Aprobación y rechazo de solicitudes.
- Gestión de convocatorias.
- Gestión de documentos.
- Generación de documentos de inscripción.
- Gestión de notificaciones.
- Gestión de proyectos de investigación.
- Generación de reportes.
- Exportación de información a PDF y Excel.
- Registro de auditoría.
- Importación de información.

---

# 6. Roles del Sistema

El sistema utiliza un modelo de usuarios asociado a un catálogo de roles.

Entre los roles contemplados actualmente se encuentran:

- Estudiante.
- Docente.
- Coordinador Institucional.

El modelo de usuario permite asociar cada cuenta con un rol determinado y controlar el acceso a las funcionalidades correspondientes.

La implementación actual mantiene una capa de compatibilidad con los roles utilizados inicialmente por el sistema.

---

# 7. Arquitectura del Sistema

SIGES está desarrollado utilizando el framework Django.

La estructura del proyecto se encuentra organizada mediante aplicaciones independientes, cada una encargada de un conjunto específico de funcionalidades.

La arquitectura sigue el patrón utilizado por Django, basado en la separación entre:

- Modelos: representación y gestión de los datos.
- Vistas: procesamiento de solicitudes y lógica de aplicación.
- Plantillas: presentación de la información al usuario.
- Formularios: validación y procesamiento de información.
- URLs: definición de las rutas del sistema.

Además, se utilizan archivos independientes de CSS y JavaScript para la presentación y comportamiento de la interfaz.

---

# 8. Tecnologías Utilizadas

## Backend

- Python
- Django 6.0.4

## Base de datos

- PostgreSQL

## Frontend

- HTML5
- CSS3
- JavaScript

## Generación de documentos

- python-docx
- ReportLab
- OpenPyXL

## Servidor de aplicación

El proyecto dispone de configuración WSGI mediante:

`semilleros.wsgi`

La configuración definitiva del servidor de aplicación y del entorno de producción será responsabilidad del equipo técnico encargado del despliegue institucional.

---

# 9. Base de Datos

El sistema utiliza PostgreSQL como sistema gestor de base de datos.

La aplicación se conecta a una base de datos denominada:

`SIGES`

La estructura de datos está compuesta por diferentes entidades relacionadas con:

- Usuarios.
- Roles.
- Estudiantes.
- Docentes.
- Programas académicos.
- Facultades.
- Semilleros.
- Convocatorias.
- Inscripciones.
- Estados.
- Proyectos.
- Productos de investigación.
- Notificaciones.
- Documentos.
- Auditoría.
- Importaciones.

Se dispone de un respaldo de la base de datos en formato PostgreSQL:

`SIGES_backup.backup`

Este archivo permite recuperar la estructura y la información de la base de datos para la instalación del sistema en otro entorno.

---

# 10. Archivos Estáticos y Multimedia

El sistema utiliza una estructura independiente para los recursos estáticos.

### Archivos estáticos

Se encuentran almacenados en:

`static/`

Incluyen:

- Hojas de estilo CSS.
- Archivos JavaScript.
- Imágenes institucionales.

### Archivos multimedia

Los archivos generados o cargados durante el funcionamiento del sistema se almacenan en:

`media/`

Estos archivos no forman parte del repositorio principal de Git debido a que corresponden a información dinámica generada durante la utilización del sistema.

---

# 11. Aplicaciones del Sistema

El proyecto está organizado en las siguientes aplicaciones Django:

| Aplicación | Función principal |
|---|---|
| `users` | Gestión de usuarios, roles, docentes y estudiantes |
| `academico` | Gestión de información académica |
| `semilleros_app` | Gestión de semilleros |
| `solicitudes` | Gestión de solicitudes e inscripciones |
| `convocatorias` | Administración de convocatorias |
| `proyectos` | Gestión de proyectos de investigación |
| `documentos` | Generación y gestión documental |
| `reportes` | Generación de reportes |
| `auditoria` | Registro y consulta de actividades del sistema |
| `notificaciones` | Gestión de notificaciones |
| `importaciones` | Procesos de importación de información |

---

# 12. Seguridad

El sistema implementa mecanismos de autenticación y control de acceso mediante usuarios y roles.

Entre las medidas implementadas se encuentran:

- Autenticación mediante usuario y contraseña.
- Modelo de usuario personalizado.
- Control de acceso según el rol.
- Restricción de funcionalidades administrativas.
- Protección de operaciones administrativas.
- Validación de solicitudes.
- Protección CSRF proporcionada por Django.
- Gestión de sesiones mediante Django.
- Control del estado activo de los usuarios.

Las configuraciones de seguridad necesarias para producción deberán ser ajustadas durante el proceso de despliegue institucional.

---

# 13. Entorno de Desarrollo

El proyecto fue desarrollado inicialmente en un entorno Windows utilizando Visual Studio Code.

Las dependencias de Python se encuentran registradas en:

`requirements.txt`

La instalación de las dependencias puede realizarse mediante:

```bash
pip install -r requirements.txt