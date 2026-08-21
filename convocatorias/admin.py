from django.contrib import admin
from .models import Convocatoria


@admin.register(Convocatoria)
class ConvocatoriaAdmin(admin.ModelAdmin):

    list_display = (
        "nombre",
        "periodo_academico",
        "fecha_inicio",
        "fecha_fin",
        "activa",
    )

    list_filter = (
        "activa",
        "tipo_convocatoria",
    )

    search_fields = (
        "nombre",
    )