from django.db import models


class Convocatoria(models.Model):
    id_convocatoria = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=150)
    periodo_academico = models.CharField(max_length=20)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    tipo_convocatoria = models.CharField(max_length=80)
    activa = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "convocatoria"
        managed = True
        ordering = ["-fecha_inicio"]
        verbose_name = "Convocatoria"
        verbose_name_plural = "Convocatorias"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(fecha_fin__gte=models.F("fecha_inicio")),
                name="chk_convocatoria_fechas",
            ),
        ]

    def __str__(self):
        return self.nombre