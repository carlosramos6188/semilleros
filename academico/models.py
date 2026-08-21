from django.db import models


# ==========================================
# FACULTAD
# ==========================================

class Facultad(models.Model):

    id_facultad = models.AutoField(
        primary_key=True
    )

    nombre = models.CharField(
        max_length=150,
        unique=True
    )

    activo = models.BooleanField(
        default=True
    )

    fecha_creacion = models.DateTimeField()

    class Meta:

        db_table = "facultad"

        managed = False

        verbose_name = "Facultad"
        verbose_name_plural = "Facultades"

    def __str__(self):

        return self.nombre


# ==========================================
# PROGRAMA
# ==========================================

class Programa(models.Model):

    id_programa = models.AutoField(
        primary_key=True
    )

    facultad = models.ForeignKey(
        Facultad,

        on_delete=models.DO_NOTHING,

        db_column="id_facultad",

        related_name="programas"
    )

    nombre = models.CharField(
        max_length=150
    )

    activo = models.BooleanField(
        default=True
    )

    fecha_creacion = models.DateTimeField()

    class Meta:

        db_table = "programa"

        managed = False

        verbose_name = "Programa"
        verbose_name_plural = "Programas"

        constraints = [

            models.UniqueConstraint(

                fields=[
                    "facultad",
                    "nombre"
                ],

                name="uq_programa_facultad"
            )
        ]

    def __str__(self):

        return self.nombre