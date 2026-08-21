from django.urls import path

from .views import (
    administrar_convocatorias,
    crear_convocatoria,
    editar_convocatoria,
    eliminar_convocatoria,
    cambiar_estado_convocatoria,
)


urlpatterns = [

    path(
        "administrar/",
        administrar_convocatorias,
        name="administrar_convocatorias"
    ),

    path(
        "crear/",
        crear_convocatoria,
        name="crear_convocatoria"
    ),

    path(
        "editar/<int:id>/",
        editar_convocatoria,
        name="editar_convocatoria"
    ),

    path(
        "eliminar/<int:id>/",
        eliminar_convocatoria,
        name="eliminar_convocatoria"
    ),

    path(
        "cambiar-estado/<int:id>/",
        cambiar_estado_convocatoria,
        name="cambiar_estado_convocatoria"
    ),

]