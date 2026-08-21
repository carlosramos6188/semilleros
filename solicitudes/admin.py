from django.contrib import admin
from .models import InscripcionSemillero, EstadoInscripcion


@admin.register(InscripcionSemillero)
class InscripcionAdmin(admin.ModelAdmin):

    list_display = ('estudiante', 'semillero', 'estado', 'fecha_solicitud')
    list_filter = ('estado',)
    search_fields = (
        'estudiante__usuario__nombres',
        'estudiante__usuario__apellidos',
        'estudiante__codigo_estudiantil',
    )
    actions = ['aprobar_inscripcion', 'rechazar_inscripcion']

    def aprobar_inscripcion(self, request, queryset):
        estado = EstadoInscripcion.objects.filter(nombre='aceptado').first()
        if estado:
            queryset.update(estado=estado)
    aprobar_inscripcion.short_description = "Aprobar inscripciones"

    def rechazar_inscripcion(self, request, queryset):
        estado = EstadoInscripcion.objects.filter(nombre='rechazado').first()
        if estado:
            queryset.update(estado=estado)
    rechazar_inscripcion.short_description = "Rechazar inscripciones"