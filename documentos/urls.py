from django.urls import path

from .views import generar_documento_inscripcion


urlpatterns = [

    path(
        "generar/<int:inscripcion_id>/",
        generar_documento_inscripcion,
        name="generar_documento_inscripcion"
    ),

]