from django.contrib import admin
from .models import Auditoria


@admin.register(Auditoria)
class AuditoriaAdmin(admin.ModelAdmin):

    list_display = (
        "fecha",
        "usuario",
        "tabla_afectada",
        "accion",
    )

    list_filter = (
        "tabla_afectada",
        "accion",
        "fecha",
    )

    search_fields = (
        "usuario__correo",
        "usuario__nombres",
        "usuario__apellidos",
        "tabla_afectada",
        "accion",
        "descripcion",
    )

    ordering = (
        "-fecha",
    )

    readonly_fields = (
        "usuario",
        "tabla_afectada",
        "accion",
        "descripcion",
        "fecha",
    )

    list_per_page = 25