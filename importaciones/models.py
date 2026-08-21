from django.db import models

from users.models import Usuario


class Importacion(models.Model):
    id_importacion = models.AutoField(primary_key=True)
    usuario_responsable = models.ForeignKey(
        Usuario,
        on_delete=models.PROTECT,
        db_column="id_usuario_responsable",
        null=True,
        blank=True,
        related_name="importaciones",
    )
    nombre_archivo = models.CharField(max_length=255)
    tipo_importacion = models.CharField(max_length=80)
    fecha_importacion = models.DateTimeField(auto_now_add=True)
    total_registros = models.IntegerField(default=0)
    registros_correctos = models.IntegerField(default=0)
    registros_error = models.IntegerField(default=0)
    estado = models.CharField(max_length=50, default="PENDIENTE")

    class Meta:
        db_table = "importacion"
        managed = True
        ordering = ["-fecha_importacion"]

    def __str__(self):
        return self.nombre_archivo


class DetalleImportacion(models.Model):
    id_detalle_importacion = models.AutoField(primary_key=True)
    importacion = models.ForeignKey(
        Importacion, on_delete=models.CASCADE, db_column="id_importacion", related_name="detalles"
    )
    numero_fila = models.IntegerField()
    estado = models.CharField(max_length=50)
    mensaje_error = models.TextField(blank=True, null=True)
    datos_originales = models.JSONField(blank=True, null=True)

    class Meta:
        db_table = "detalle_importacion"
        managed = True

    def __str__(self):
        return f"{self.importacion} - fila {self.numero_fila}"