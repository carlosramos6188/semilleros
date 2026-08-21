from django.db import models

from users.models import Usuario


class Notificacion(models.Model):

    id_notificacion = models.AutoField(primary_key=True)

    # Usuario que recibe la notificación
    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        db_column="id_usuario",
        related_name="notificaciones"
    )

    # Usuario relacionado con la notificación
    # Ejemplo: el estudiante que acaba de registrarse
    usuario_relacionado = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column="id_usuario_relacionado",
        related_name="notificaciones_relacionadas"
    )

    titulo = models.CharField(max_length=180)

    mensaje = models.TextField()

    leida = models.BooleanField(default=False)

    fecha_creacion = models.DateTimeField(auto_now_add=True)


    class Meta:

        db_table = "notificacion"

        managed = True

        ordering = ["-fecha_creacion"]


    def __str__(self):

        return self.titulo