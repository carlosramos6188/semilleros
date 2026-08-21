# Base de Datos

## Sistema de Gestión de Semilleros

---

# Motor de Base de Datos

SQLite

---

# Modelo Entidad - Relación

El sistema está compuesto por tres entidades principales:

- Usuario
- Semillero
- Inscripción

---

# Tabla: Usuario

Descripción:

Almacena la información de los usuarios que acceden al sistema.

Campos:

| Campo | Tipo | Descripción |
|--------|------|-------------|
| id | Integer | Identificador único |
| username | CharField | Nombre de usuario |
| password | CharField | Contraseña cifrada |
| email | EmailField | Correo electrónico |
| rol | CharField | Rol del usuario |

Relaciones:

- Puede pertenecer a varios semilleros mediante Inscripción.

---

# Tabla: Semillero

Descripción:

Contiene la información de los semilleros registrados.

Campos:

| Campo | Tipo |
|--------|------|
| id | Integer |
| nombre | CharField |
| facultad | CharField |
| programa | CharField |
| descripcion | TextField |
| linea_investigacion | CharField |
| justificacion | TextField |
| estado | CharField |

Relaciones:

- Tiene varios coordinadores (ManyToMany).
- Puede tener muchas inscripciones.

---

# Tabla: InscripcionSemillero

Descripción:

Relaciona un estudiante con un semillero.

Campos:

| Campo | Tipo |
|--------|------|
| id | Integer |
| usuario | ForeignKey |
| semillero | ForeignKey |
| estado | CharField |
| fecha | DateTime |

Estados posibles:

- Pendiente
- Aceptado
- Rechazado

---

# Relaciones

Usuario

1 -------- N

InscripcionSemillero

N -------- 1

Semillero

---

# Restricciones implementadas

- Un estudiante solo puede pertenecer a un semillero aprobado.
- No se permiten inscripciones duplicadas al mismo semillero.
- Solo el coordinador puede aprobar o rechazar solicitudes.