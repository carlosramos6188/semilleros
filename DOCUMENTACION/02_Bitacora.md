# Bitácora del Proyecto

---

## Versión 1.0

### Fecha

Julio 2026

### Actividades realizadas

- Creación del proyecto Django.
- Configuración del entorno.
- Creación de aplicaciones.
- Diseño de la base de datos.
- Implementación del sistema de autenticación.
- Implementación de roles.
- Desarrollo del Dashboard.
- Desarrollo del Panel del Coordinador.
- Implementación de inscripción a semilleros.
- Aprobación y rechazo de solicitudes.
- Implementación del buscador.
- Implementación de filtros.
- Separación de archivos CSS y JavaScript.
- Modernización de la interfaz gráfica.

---

### Estado

🟢 Proyecto funcional.

## Sprint 1 - Paso 1

**Fecha:** Julio de 2026

**Actividad:**
- Se creó la vista `detalle_semillero`.
- Se registró la ruta `/semilleros/detalle/<id>/`.
- Se integró la aplicación `semilleros_app` al archivo principal de rutas.

**Estado:**
✅ Completado.
## Sprint 2 - Paso 1

**Fecha:** Julio de 2026

**Actividad:**
- Se creó la vista `perfil`.
- Se consultan las inscripciones del estudiante.
- Se preparó la estructura del módulo de perfil.

**Estado:**
✅ Completado.
## Sprint 2 - Paso 4

**Actividad:**

- Se creó la vista "Mi Perfil".
- Se muestran los datos del usuario autenticado.
- Se listan las solicitudes realizadas por el estudiante con su estado y fecha.

**Estado:**
✅ Completado.
# Sprint 4 - Administración de Semilleros

## Objetivo

Implementar un módulo de administración de semilleros exclusivo para el coordinador, permitiendo realizar operaciones CRUD (Crear, Leer, Actualizar y Eliminar).

---

## Actividades realizadas

### 1. Creación del formulario

Se creó el archivo:

semilleros_app/forms.py

utilizando ModelForm para administrar los registros del modelo Semillero.

---

### 2. Desarrollo del CRUD

Se implementaron las siguientes vistas en:

semilleros_app/views.py

- administrar_semilleros()
- crear_semillero()
- editar_semillero()
- eliminar_semillero()
- detalle_semillero()

Todas las vistas administrativas fueron protegidas mediante autenticación y validación del rol "coordinador".

---

### 3. Configuración de rutas

Se actualizaron las rutas de la aplicación:

semilleros_app/urls.py

agregando:

- administrar/
- crear/
- editar/<id>/
- eliminar/<id>/
- detalle/<id>/

---

### 4. Administración de Semilleros

Se desarrolló la interfaz:

administrar_semilleros.html

incluyendo:

- Listado de semilleros
- Botón para crear semilleros
- Botón para editar
- Botón para eliminar
- Buscador en tiempo real

---

### 5. Diseño

Se creó el archivo:

static/css/administrar_semilleros.css

manteniendo la identidad visual utilizada en el resto del sistema.

---

### 6. Formulario reutilizable

Se reemplazaron las vistas independientes de crear y editar por una única plantilla:

form_semillero.html

reutilizando el mismo formulario para ambas operaciones.

---

### 7. Seguridad

Se verificó que únicamente los usuarios con rol "Coordinador" puedan:

- Crear semilleros
- Editar semilleros
- Eliminar semilleros

Los estudiantes reciben un mensaje de acceso denegado al intentar acceder directamente mediante la URL.

---

### 8. Pruebas realizadas

Se realizaron pruebas funcionales del CRUD verificando:

- Creación de semilleros.
- Edición de registros.
- Eliminación de registros.
- Funcionamiento del buscador.
- Restricción por roles.

Resultado:

Todas las pruebas fueron exitosas.

---

## Estado del Sprint

✅ Finalizado correctamente.

# Sprint 5 - Administración de Usuarios

## Objetivo

Implementar un módulo de administración de usuarios para que el coordinador pueda gestionar las cuentas del sistema sin depender del panel de administración de Django.

---

## Actividades realizadas

### 1. Creación del formulario

Se creó el archivo:

users/forms.py

utilizando ModelForm para administrar los registros del modelo Usuario.

---

### 2. Desarrollo del CRUD

Se implementaron las siguientes vistas en:

users/views.py

- administrar_usuarios()
- crear_usuario()
- editar_usuario()
- cambiar_estado_usuario()

---

### 3. Configuración de rutas

Se creó el archivo:

users/urls.py

incluyendo las rutas:

- administrar/
- crear/
- editar/<id>/
- estado/<id>/

---

### 4. Administración de usuarios

Se desarrolló la interfaz:

administrar_usuarios.html

incluyendo:

- Listado de usuarios.
- Botón para crear usuarios.
- Botón para editar.
- Activar usuarios.
- Desactivar usuarios.
- Buscador (preparado para futuras mejoras).

---

### 5. Formulario reutilizable

Se creó la plantilla:

form_usuario.html

utilizada tanto para crear como para editar usuarios.

---

### 6. Seguridad

Se implementaron las siguientes medidas:

- Acceso exclusivo para coordinadores.
- Protección para impedir que un coordinador se desactive a sí mismo.
- La contraseña solo se solicita al crear un usuario.
- La contraseña no se muestra durante la edición.

---

### 7. Diseño

Se desarrollaron los archivos:

static/css/administrar_usuarios.css

static/css/form_usuario.css

manteniendo la misma identidad visual del resto del sistema.

---

### 8. Pruebas realizadas

Se verificó correctamente:

- Creación de usuarios.
- Edición de usuarios.
- Activación de usuarios.
- Desactivación de usuarios.
- Restricción por roles.
- Ocultamiento del campo contraseña durante la edición.

Resultado:

Todas las pruebas fueron exitosas.

---

## Estado del Sprint

## ✅ Finalizado correctamente.
Sprint 5 – Gestión de Solicitudes y Dashboard del Coordinador

Estado: ✅ Finalizado

Fecha: 05 de julio de 2026

## Objetivo del Sprint

Desarrollar el módulo de gestión de solicitudes de inscripción a semilleros y construir el Dashboard del Coordinador, permitiendo centralizar la administración de usuarios, semilleros y solicitudes del Sistema Integral de Gestión de Semilleros (SIGES).

## Actividades desarrolladas
Módulo de Solicitudes
Se implementó la visualización de todas las solicitudes de inscripción realizadas por los estudiantes.
Se desarrolló el proceso de aprobación y rechazo de solicitudes por parte del Coordinador.
Se implementó la validación para garantizar que un estudiante solo pueda pertenecer a un semillero con estado Aceptado.
Se agregaron mensajes de confirmación utilizando el sistema de mensajes (Toasts) de Django.
Dashboard del Coordinador

Se desarrolló el panel principal del Coordinador con indicadores generales del sistema.

## Se implementaron las siguientes tarjetas estadísticas:

Total de semilleros.
Total de usuarios.
Total de solicitudes.
Solicitudes pendientes.
Solicitudes aprobadas.
Solicitudes rechazadas.

## También se implementaron los accesos rápidos para:

Gestión de solicitudes.
Administración de semilleros.
Administración de usuarios.

Además, se incorporó la sección Actividad reciente, donde el Coordinador puede visualizar las últimas solicitudes realizadas por los estudiantes junto con su estado y fecha de registro.

## Mejoras de la interfaz

Durante este Sprint se realizó una actualización visual importante del sistema.

Se implementaron las siguientes mejoras:

Rediseño completo del Dashboard del Coordinador.
Diseño moderno basado en tarjetas (Cards).
Implementación de accesos rápidos con diseño institucional.
Unificación de la línea gráfica del sistema.
Optimización del archivo base.css para centralizar los estilos globales.
Organización y limpieza del archivo dashboard_coordinador.css.
Mejora de colores, tipografía, iconografía y espaciados.
Adaptación del diseño para dispositivos móviles (Responsive).
## Estado del Sprint: ✅ FINALIZADO