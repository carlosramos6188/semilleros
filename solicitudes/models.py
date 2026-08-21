from django.db import models

from convocatorias.models import Convocatoria
from semilleros_app.models import Semillero
from users.models import Estudiante


class EstadoInscripcion(models.Model):

    id_estado_inscripcion = models.AutoField(primary_key=True)

    nombre = models.CharField(
        max_length=100,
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
        db_table = "estado_inscripcion"
        managed = True

    def __str__(self):
        return self.nombre


class InscripcionSemillero(models.Model):

    # ==========================================
    # IDENTIFICACIÓN
    # ==========================================

    id_inscripcion = models.AutoField(
        primary_key=True
    )

    # ==========================================
    # RELACIONES
    # ==========================================

    estudiante = models.ForeignKey(
        Estudiante,
        on_delete=models.CASCADE,
        db_column="id_estudiante",
        related_name="inscripciones"
    )

    semillero = models.ForeignKey(
        Semillero,
        on_delete=models.CASCADE,
        db_column="id_semillero",
        related_name="inscripciones"
    )

    convocatoria = models.ForeignKey(
        Convocatoria,
        on_delete=models.PROTECT,
        db_column="id_convocatoria",
        related_name="inscripciones"
    )

    estado = models.ForeignKey(
        EstadoInscripcion,
        on_delete=models.PROTECT,
        db_column="id_estado_inscripcion",
        related_name="inscripciones"
    )

    # ==========================================
    # INFORMACIÓN DE LA SOLICITUD
    # ==========================================

    historico_notas_url = models.TextField(
        blank=True,
        null=True
    )

    observacion = models.TextField(
        blank=True,
        null=True
    )

    fecha_solicitud = models.DateTimeField(
        auto_now_add=True
    )

    fecha_respuesta = models.DateTimeField(
        blank=True,
        null=True
    )

    # ==========================================
    # DOCUMENTACIÓN DE INSCRIPCIÓN
    # ==========================================

    ESTADO_DOCUMENTAL_PENDIENTE = "pendiente"

    ESTADO_DOCUMENTAL_GENERADO = "generado"

    ESTADO_DOCUMENTAL_CARGADO = "cargado"

    ESTADO_DOCUMENTAL_APROBADO = "aprobado"

    ESTADO_DOCUMENTAL_RECHAZADO = "rechazado"

    ESTADOS_DOCUMENTALES = [
        (
            ESTADO_DOCUMENTAL_PENDIENTE,
            "Pendiente de documentación"
        ),
        (
            ESTADO_DOCUMENTAL_GENERADO,
            "Documento generado"
        ),
        (
            ESTADO_DOCUMENTAL_CARGADO,
            "Documento firmado cargado"
        ),
        (
            ESTADO_DOCUMENTAL_APROBADO,
            "Documentación aprobada"
        ),
        (
            ESTADO_DOCUMENTAL_RECHAZADO,
            "Documentación rechazada"
        ),
    ]

    estado_documental = models.CharField(
        max_length=30,
        choices=ESTADOS_DOCUMENTALES,
        default=ESTADO_DOCUMENTAL_PENDIENTE
    )

    # ==========================================
    # DOCUMENTO F IV 002 GENERADO
    # ==========================================

    documento_inscripcion = models.FileField(
        upload_to="inscripciones/documentos_generados/",
        blank=True,
        null=True
    )

    # ==========================================
    # DOCUMENTO FIRMADO POR EL ESTUDIANTE
    # ==========================================

    documento_firmado = models.FileField(
        upload_to="inscripciones/documentos_firmados/",
        blank=True,
        null=True
    )

    fecha_carga_documento = models.DateTimeField(
        blank=True,
        null=True
    )

    fecha_revision_documento = models.DateTimeField(
        blank=True,
        null=True
    )

    # ==========================================
    # OBSERVACIÓN DE LA REVISIÓN DOCUMENTAL
    # ==========================================

    observacion_documental = models.TextField(
        blank=True,
        null=True
    )

    # ==========================================
    # OFICIALIZACIÓN
    # ==========================================

    fecha_oficializacion = models.DateTimeField(
        blank=True,
        null=True
    )

    # ==========================================
    # CONFIGURACIÓN
    # ==========================================

    class Meta:

        db_table = "inscripcion_semillero"

        managed = True

        constraints = [
            models.UniqueConstraint(
                fields=[
                    "estudiante",
                    "semillero",
                    "convocatoria"
                ],
                name="uq_inscripcion_convocatoria"
            ),
        ]

    def __str__(self):

        return (
            f"{self.estudiante} - "
            f"{self.semillero} - "
            f"{self.estado}"
        )