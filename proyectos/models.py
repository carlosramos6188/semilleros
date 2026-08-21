from django.db import models

from semilleros_app.models import Semillero, Semillerista


class TipoProducto(models.Model):
    id_tipo_producto = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=120, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = "tipo_producto"
        managed = True

    def __str__(self):
        return self.nombre


class SubtipoProducto(models.Model):
    id_subtipo_producto = models.AutoField(primary_key=True)
    tipo_producto = models.ForeignKey(
        TipoProducto, on_delete=models.CASCADE, db_column="id_tipo_producto", related_name="subtipos"
    )
    nombre = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = "subtipo_producto"
        managed = True
        constraints = [
            models.UniqueConstraint(
                fields=["tipo_producto", "nombre"], name="uq_subtipo_por_tipo"
            ),
        ]

    def __str__(self):
        return self.nombre


class Proyecto(models.Model):
    id_proyecto = models.AutoField(primary_key=True)
    semillero = models.ForeignKey(
        Semillero, on_delete=models.CASCADE, db_column="id_semillero", related_name="proyectos"
    )
    nombre = models.CharField(max_length=180)
    descripcion = models.TextField(blank=True, null=True)
    fecha_inicio = models.DateField(blank=True, null=True)
    fecha_fin = models.DateField(blank=True, null=True)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "proyecto"
        managed = True
        constraints = [
            models.CheckConstraint(
                condition=(
                    models.Q(fecha_fin__isnull=True)
                    | models.Q(fecha_inicio__isnull=True)
                    | models.Q(fecha_fin__gte=models.F("fecha_inicio"))
                ),
                name="chk_proyecto_fechas",
            ),
        ]

    def __str__(self):
        return self.nombre


class ProyectoIntegrante(models.Model):
    id_proyecto_integrante = models.AutoField(primary_key=True)
    proyecto = models.ForeignKey(
        Proyecto, on_delete=models.CASCADE, db_column="id_proyecto", related_name="integrantes"
    )
    semillerista = models.ForeignKey(
        Semillerista, on_delete=models.CASCADE, db_column="id_semillerista", related_name="proyectos_integrante"
    )
    rol_en_proyecto = models.CharField(max_length=100, blank=True, null=True)
    fecha_vinculacion = models.DateField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = "proyecto_integrante"
        managed = True
        constraints = [
            models.UniqueConstraint(
                fields=["proyecto", "semillerista"], name="uq_proyecto_semillerista"
            ),
        ]

    def __str__(self):
        return f"{self.semillerista} - {self.proyecto}"


class ProductoInvestigacion(models.Model):
    id_producto = models.AutoField(primary_key=True)
    semillero = models.ForeignKey(
        Semillero, on_delete=models.CASCADE, db_column="id_semillero", related_name="productos"
    )
    proyecto = models.ForeignKey(
        Proyecto,
        on_delete=models.PROTECT,
        db_column="id_proyecto",
        null=True,
        blank=True,
        related_name="productos",
    )
    tipo_producto = models.ForeignKey(
        TipoProducto, on_delete=models.PROTECT, db_column="id_tipo_producto", related_name="productos"
    )
    subtipo_producto = models.ForeignKey(
        SubtipoProducto,
        on_delete=models.PROTECT,
        db_column="id_subtipo_producto",
        null=True,
        blank=True,
        related_name="productos",
    )
    nombre = models.CharField(max_length=200)
    fecha_producto = models.DateField(blank=True, null=True)
    descripcion = models.TextField(blank=True, null=True)
    soporte_url = models.TextField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "producto_investigacion"
        managed = True

    def __str__(self):
        return self.nombre


class ProductoAutor(models.Model):
    id_producto_autor = models.AutoField(primary_key=True)
    producto = models.ForeignKey(
        ProductoInvestigacion, on_delete=models.CASCADE, db_column="id_producto", related_name="autores"
    )
    semillerista = models.ForeignKey(
        Semillerista, on_delete=models.CASCADE, db_column="id_semillerista", related_name="productos_autor"
    )
    rol_autor = models.CharField(max_length=80, blank=True, null=True)

    class Meta:
        db_table = "producto_autor"
        managed = True
        constraints = [
            models.UniqueConstraint(
                fields=["producto", "semillerista"], name="uq_producto_autor"
            ),
        ]

    def __str__(self):
        return f"{self.semillerista} - {self.producto}"