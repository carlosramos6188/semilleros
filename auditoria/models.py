from django.db import models

from users.models import Usuario


class Auditoria(models.Model):
    id_auditoria = models.AutoField(primary_key=True)
    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.PROTECT,
        db_column="id_usuario",
        null=True,
        blank=True,
        related_name="auditorias",
    )
    tabla_afectada = models.CharField(max_length=100)
    accion = models.CharField(max_length=50)
    descripcion = models.TextField(blank=True, null=True)
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "auditoria"
        managed = True
        ordering = ["-fecha"]
        verbose_name = "Auditoría"
        verbose_name_plural = "Auditorías"

    def __str__(self):
        usuario = self.usuario.get_full_name() if self.usuario else "Sistema"
        return f"{usuario} - {self.tabla_afectada} - {self.accion}"