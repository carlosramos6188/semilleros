from django.contrib.auth.base_user import AbstractBaseUser
from django.db import models

from academico.models import Programa
from users.managers import UsuarioManager


class Rol(models.Model):
    id_rol = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=80, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = "rol"
        managed = True

    def __str__(self):
        return self.nombre


class CausaInactividad(models.Model):
    id_causa_inactividad = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = "causa_inactividad"
        managed = True

    def __str__(self):
        return self.nombre


class CausaSalida(models.Model):
    id_causa_salida = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = "causa_salida"
        managed = True

    def __str__(self):
        return self.nombre


class Usuario(AbstractBaseUser):
    """
    Reemplaza al Usuario(AbstractUser) anterior. Ahora está respaldado
    directamente por la tabla 'usuario' del esquema SIGES.

    NOTA: no incluye PermissionsMixin porque la tabla no tiene columnas
    is_staff / is_superuser. Si quieres usar el admin de Django, agrega
    esas columnas (ver README) y añade PermissionsMixin de nuevo.
    """

    id_usuario = models.AutoField(primary_key=True)
    rol_fk = models.ForeignKey(
        Rol,
        on_delete=models.PROTECT,
        db_column="id_rol",
        related_name="usuarios",
    )
    tipo_documento = models.CharField(max_length=30, blank=True, null=True)
    documento = models.CharField(max_length=30, unique=True, blank=True, null=True)
    nombres = models.CharField(max_length=120)
    apellidos = models.CharField(max_length=120)
    correo = models.CharField(max_length=150, unique=True, blank=True, null=True)
    telefono = models.CharField(max_length=30, blank=True, null=True)
    # 'password' es el nombre que Django espera internamente (set_password,
    # check_password, etc). Lo mapeamos a la columna real 'password_hash'.
    password = models.TextField(db_column="password_hash", blank=True, null=True)
    last_login = None  # tu tabla 'usuario' no tiene esta columna, la desactivamos
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    objects = UsuarioManager()

    USERNAME_FIELD = "correo"
    REQUIRED_FIELDS = ["nombres", "apellidos"]

    class Meta:
        db_table = "usuario"
        managed = True

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"

    def get_full_name(self):
        return f"{self.nombres} {self.apellidos}"

    def get_short_name(self):
        return self.nombres

    # --- Compatibilidad con tu código existente ---
    # users/decorators.py usa `request.user.rol` como string
    # ("coordinador", "docente", "estudiante"). Con el nuevo esquema
    # 'rol' es una FK, así que exponemos esta propiedad para no tener
    # que reescribir los decoradores.
    # Mapeo temporal: tu código (decoradores, vistas) todavía piensa en
    # 3 roles simples. El catálogo real tiene 6. Los que no están
    # mapeados explícitamente quedan sin privilegios elevados por
    # seguridad (mejor negar de más que de menos, mientras se define
    # el sistema de permisos completo).
    ROL_MAP = {
        "Estudiante": "estudiante",
        "Docente": "docente",
        "Coordinador Institucional": "coordinador",
    }

    @property
    def rol(self):
        nombre_real = self.rol_fk.nombre
        return self.ROL_MAP.get(nombre_real, nombre_real.lower())

    @property
    def is_active(self):
        return self.activo

    @property
    def is_staff(self):
        return self.rol_fk.nombre == "Coordinador Institucional"

    @property
    def is_superuser(self):
        return False

    def has_perm(self, perm, obj=None):
        return self.is_staff

    def has_module_perms(self, app_label):
        return self.is_staff


class Docente(models.Model):
    id_docente = models.AutoField(primary_key=True)
    usuario = models.OneToOneField(
        Usuario, on_delete=models.CASCADE, db_column="id_usuario", related_name="docente"
    )
    programa = models.ForeignKey(
        Programa,
        on_delete=models.PROTECT,
        db_column="id_programa",
        null=True,
        blank=True,
        related_name="docentes",
    )
    tipo_docente = models.CharField(max_length=80, blank=True, null=True)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "docente"
        managed = True

    def __str__(self):
        return str(self.usuario)


class Estudiante(models.Model):
    id_estudiante = models.AutoField(primary_key=True)
    usuario = models.OneToOneField(
        Usuario, on_delete=models.CASCADE, db_column="id_usuario", related_name="estudiante"
    )
    codigo_estudiantil = models.CharField(max_length=50, unique=True)
    programa = models.ForeignKey(
        Programa,
        on_delete=models.PROTECT,
        db_column="id_programa",
        related_name="estudiantes",
    )
    semestre = models.IntegerField(blank=True, null=True)
    promedio_acumulado = models.DecimalField(
        max_digits=3, decimal_places=2, blank=True, null=True
    )
    matricula_activa = models.BooleanField(default=True)
    proceso_disciplinario = models.BooleanField(default=False)
    estado_academico = models.CharField(max_length=80, blank=True, null=True)
    activo = models.BooleanField(default=True)
    causa_inactividad = models.ForeignKey(
        CausaInactividad,
        on_delete=models.PROTECT,
        db_column="id_causa_inactividad",
        null=True,
        blank=True,
        related_name="estudiantes",
    )
    fecha_inactividad = models.DateField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "estudiante"
        managed = True
        constraints = [
            models.CheckConstraint(
                condition=models.Q(semestre__gte=1), name="estudiante_semestre_check"
            ),
        ]

    def __str__(self):
        return str(self.usuario)