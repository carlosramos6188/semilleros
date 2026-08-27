@"
# Historial de Versiones
## Sistema Integral de Gestión de Semilleros (SIGES)

---

## Información del documento

**Proyecto:** Sistema Integral de Gestión de Semilleros (SIGES)

**Tipo de documento:** Historial de versiones

**Sistema de control de versiones:** Git

**Repositorio remoto:** GitHub

**Rama principal:** `main`

---

# 1. Propósito

Este documento registra la evolución del código fuente del Sistema Integral de Gestión de Semilleros (SIGES), incluyendo las principales versiones, cambios realizados y estados relevantes del proyecto.

El historial permite mantener trazabilidad sobre las modificaciones realizadas durante el desarrollo y facilita la identificación de los diferentes estados del sistema.

---

# 2. Control de Versiones

El proyecto utiliza Git como sistema de control de versiones.

El código fuente se encuentra almacenado en un repositorio remoto de GitHub y se utiliza la rama `main` como rama principal de desarrollo.

El repositorio permite conservar el historial de modificaciones y facilita la continuidad del desarrollo desde diferentes equipos.

---

# 3. Versiones del Proyecto

## Versión 1.0 — Versión Inicial

**Commit:** `5d73128`

**Mensaje del commit:**

`Version inicial del Sistema de Gestion de Semilleros`

### Descripción

Esta versión corresponde a la primera versión registrada formalmente del proyecto en Git.

Incluye la estructura inicial y funcional del Sistema Integral de Gestión de Semilleros.

### Componentes incluidos

- Proyecto principal de Django.
- Aplicaciones funcionales del sistema.
- Modelos y migraciones.
- Vistas.
- Formularios.
- Plantillas HTML.
- Archivos CSS.
- Archivos JavaScript.
- Sistema de autenticación.
- Gestión de usuarios y roles.
- Gestión de semilleros.
- Gestión de solicitudes.
- Gestión de convocatorias.
- Gestión documental.
- Notificaciones.
- Auditoría.
- Reportes.
- Módulo de importaciones.
- Documentación inicial.
- Plantilla documental institucional.

### Estado

**Estable y funcional.**

---

# 4. Versión 1.1 — Incorporación de Dependencias

**Commit:** `8680739`

**Mensaje del commit:**

`Agregar dependencias del proyecto`

### Descripción

Se incorporó el archivo `requirements.txt` con las dependencias utilizadas por el entorno de desarrollo del proyecto.

Este archivo permite identificar las bibliotecas y versiones necesarias para preparar el entorno de ejecución del sistema en otro equipo.

### Principales dependencias

Entre las dependencias registradas se encuentran:

- Django.
- Psycopg.
- OpenPyXL.
- Pillow.
- Python-docx.
- ReportLab.
- Requests.
- Uvicorn.
- FastAPI y sus dependencias asociadas.

### Estado

**Estable y funcional.**

---

# 5. Estado Actual del Repositorio

El repositorio contiene actualmente los cambios registrados hasta la versión `1.1`.

La rama principal utilizada es:

`main`

Los últimos commits registrados son:

| Commit | Versión | Descripción |
|---|---|---|
| `8680739` | 1.1 | Agregar dependencias del proyecto |
| `5d73128` | 1.0 | Versión inicial del Sistema de Gestión de Semilleros |

---

# 6. Archivos de Control del Proyecto

Como parte de la organización del proyecto se utilizan los siguientes archivos:

### `.gitignore`

Define los archivos y directorios que no deben ser incluidos en el repositorio, entre ellos:

- Entornos virtuales.
- Base de datos local SQLite.
- Variables de entorno.
- Archivos multimedia generados por usuarios.
- Archivos temporales de Python.
- Configuraciones locales de Visual Studio Code.
- Archivos de sistema.
- Archivos de registro.

### `requirements.txt`

Contiene las dependencias Python necesarias para instalar el entorno requerido por SIGES.

### Documentación

La documentación técnica se encuentra organizada dentro del directorio:

`DOCUMENTACION/`

Actualmente contiene:

- `01_Proyecto.md`
- `02_Bitacora.md`
- `03_HistorialVersiones.md`
- `04_BaseDatos.md`
- `05_Modulos.md`

---

# 7. Estrategia de Versionamiento

A medida que continúe el desarrollo, las modificaciones relevantes deberán registrarse mediante commits descriptivos.

Se recomienda utilizar mensajes que permitan identificar claramente el propósito de cada cambio.

Ejemplos:

- `Agregar módulo de convocatorias`
- `Actualizar gestión de solicitudes`
- `Corregir validación de inscripciones`
- `Mejorar dashboard del coordinador`
- `Actualizar documentación`
- `Preparar configuración para producción`

---

# 8. Continuidad del Desarrollo

El uso de Git y GitHub permite continuar el desarrollo del sistema desde diferentes equipos.

Para continuar el proyecto en un nuevo equipo será necesario:

1. Clonar el repositorio.
2. Instalar Python.
3. Crear un entorno virtual.
4. Instalar las dependencias mediante `requirements.txt`.
5. Instalar y configurar PostgreSQL.
6. Crear la base de datos correspondiente.
7. Restaurar el respaldo de la base de datos cuando sea necesario.
8. Configurar las variables y parámetros de conexión.
9. Ejecutar las migraciones correspondientes.
10. Ejecutar las pruebas y verificaciones del sistema.

---

# 9. Próximas Versiones

Las futuras modificaciones del sistema deberán registrarse en este documento cuando representen cambios funcionales, técnicos o estructurales importantes.

Cada nueva versión deberá incluir como mínimo:

- Número o identificador de versión.
- Fecha de modificación.
- Commit asociado.
- Descripción del cambio.
- Componentes afectados.
- Estado de la versión.

---

# 10. Estado del Documento

**Documento:** Historial de Versiones

**Proyecto:** Sistema Integral de Gestión de Semilleros (SIGES)

**Versión del documento:** 1.0

**Estado:** En actualización continua

**Última actualización:** Agosto de 2026
"@ | Set-Content .\DOCUMENTACION\03_HistorialVersiones.md -Encoding UTF8