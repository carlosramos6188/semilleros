from django.db import models

from academico.models import Programa
from convocatorias.models import Convocatoria
from users.models import Docente, Estudiante, Usuario, CausaSalida


class EstadoSemillero(models.Model):

    id_estado_semillero = models.AutoField(
        primary_key=True
    )

    nombre = models.CharField(
        max_length=80,
        unique=True
    )

    descripcion = models.TextField(
        blank=True,
        null=True
    )

    activo = models.BooleanField(
        default=True
    )

    class Meta:

        db_table = "estado_semillero"

        managed = False

        verbose_name = "Estado de semillero"
        verbose_name_plural = "Estados de semillero"

    def __str__(self):

        return self.nombre

class Semillero(models.Model):

    id_semillero = models.AutoField(
        primary_key=True
    )

    codigo = models.CharField(
        max_length=50,
        unique=True,
        blank=True,
        null=True
    )

    nombre = models.CharField(
        max_length=180
    )

    descripcion = models.TextField(
        blank=True,
        null=True
    )

    justificacion = models.TextField(
        blank=True,
        null=True
    )

    linea_investigacion = models.CharField(
        max_length=180,
        blank=True,
        null=True
    )

    programa = models.ForeignKey(
        Programa,
        on_delete=models.DO_NOTHING,
        db_column="id_programa",
        related_name="semilleros"
    )

    estado = models.ForeignKey(
        EstadoSemillero,
        on_delete=models.DO_NOTHING,
        db_column="id_estado_semillero",
        related_name="semilleros"
    )

    convocatoria = models.ForeignKey(
        Convocatoria,
        on_delete=models.DO_NOTHING,
        db_column="id_convocatoria",
        null=True,
        blank=True,
        related_name="semilleros"
    )

    recibe_inscripciones = models.BooleanField(
        default=False
    )

    activo = models.BooleanField(
        default=True
    )

    fecha_creacion = models.DateTimeField()

    fecha_aprobacion = models.DateField(
        blank=True,
        null=True
    )

    fecha_inactivacion = models.DateField(
        blank=True,
        null=True
    )

    motivo_inactivacion = models.TextField(
        blank=True,
        null=True
    )

    class Meta:

        db_table = "semillero"

        managed = False

        verbose_name = "Semillero"
        verbose_name_plural = "Semilleros"

    def __str__(self):

        return self.nombre


class SemilleroCoordinador(models.Model):
    id_semillero_coordinador = models.AutoField(primary_key=True)
    semillero = models.ForeignKey(
        Semillero, on_delete=models.CASCADE, db_column="id_semillero", related_name="coordinadores"
    )
    docente = models.ForeignKey(
        Docente, on_delete=models.PROTECT, db_column="id_docente", related_name="semilleros_coordinados"
    )
    coordinador_principal = models.BooleanField(default=False)
    activo = models.BooleanField(default=True)
    fecha_vinculacion = models.DateField(auto_now_add=True)
    fecha_salida = models.DateField(blank=True, null=True)

    class Meta:
        db_table = "semillero_coordinador"
        managed = True
        constraints = [
            models.UniqueConstraint(
                fields=["semillero", "docente"], name="uq_semillero_docente"
            ),
            # Solo puede haber UN coordinador principal activo por semillero
            models.UniqueConstraint(
                fields=["semillero"],
                condition=models.Q(coordinador_principal=True, activo=True),
                name="uq_coordinador_principal_activo",
            ),
        ]

    def __str__(self):
        return f"{self.docente} - {self.semillero}"


class Semillerista(models.Model):
    id_semillerista = models.AutoField(primary_key=True)
    estudiante = models.ForeignKey(
        Estudiante, on_delete=models.PROTECT, db_column="id_estudiante", related_name="semillerista_set"
    )
    semillero = models.ForeignKey(
        Semillero, on_delete=models.CASCADE, db_column="id_semillero", related_name="semilleristas"
    )
    fecha_ingreso = models.DateField(auto_now_add=True)
    fecha_salida = models.DateField(blank=True, null=True)
    activo = models.BooleanField(default=True)
    causa_salida = models.ForeignKey(
        CausaSalida,
        on_delete=models.PROTECT,
        db_column="id_causa_salida",
        null=True,
        blank=True,
        related_name="semilleristas",
    )
    observacion_salida = models.TextField(blank=True, null=True)

    class Meta:
        db_table = "semillerista"
        managed = True
        constraints = [
            # Un estudiante solo puede estar activo en un semillero a la vez
            models.UniqueConstraint(
                fields=["estudiante"],
                condition=models.Q(activo=True),
                name="uq_estudiante_semillerista_activo",
            ),
        ]

    def __str__(self):
        return f"{self.estudiante} - {self.semillero}"


class HistorialEstadoSemillero(models.Model):
    id_historial_estado_semillero = models.AutoField(primary_key=True)
    semillero = models.ForeignKey(
        Semillero, on_delete=models.CASCADE, db_column="id_semillero", related_name="historial_estados"
    )
    estado_anterior = models.CharField(max_length=80, blank=True, null=True)
    estado_nuevo = models.CharField(max_length=80)
    usuario_responsable = models.ForeignKey(
        Usuario,
        on_delete=models.PROTECT,
        db_column="id_usuario_responsable",
        null=True,
        blank=True,
        related_name="+",
    )
    fecha_cambio = models.DateTimeField(auto_now_add=True)
    observacion = models.TextField(blank=True, null=True)

    class Meta:
        db_table = "historial_estado_semillero"
        managed = True


class HistorialEstadoSemillerista(models.Model):
    id_historial_estado_semillerista = models.AutoField(primary_key=True)
    semillerista = models.ForeignKey(
        Semillerista, on_delete=models.CASCADE, db_column="id_semillerista", related_name="historial_estados"
    )
    estado_anterior = models.CharField(max_length=80, blank=True, null=True)
    estado_nuevo = models.CharField(max_length=80)
    usuario_responsable = models.ForeignKey(
        Usuario,
        on_delete=models.PROTECT,
        db_column="id_usuario_responsable",
        null=True,
        blank=True,
        related_name="+",
    )
    fecha_cambio = models.DateTimeField(auto_now_add=True)
    causa_salida = models.ForeignKey(
        CausaSalida,
        on_delete=models.PROTECT,
        db_column="id_causa_salida",
        null=True,
        blank=True,
        related_name="+",
    )
    observacion = models.TextField(blank=True, null=True)

    class Meta:
        db_table = "historial_estado_semillerista"
        managed = True