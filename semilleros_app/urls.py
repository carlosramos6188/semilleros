from django.urls import path

from .views import (
    administrar_semilleros,
    crear_semillero,
    editar_semillero,
    eliminar_semillero,
    detalle_semillero
)

urlpatterns = [

    # Panel de administración
    path(
        "administrar/",
        administrar_semilleros,
        name="administrar_semilleros"
    ),

    # Crear
    path(
        "crear/",
        crear_semillero,
        name="crear_semillero"
    ),

    # Editar
    path(
        "editar/<int:id>/",
        editar_semillero,
        name="editar_semillero"
    ),

    # Eliminar
    path(
        "eliminar/<int:id>/",
        eliminar_semillero,
        name="eliminar_semillero"
    ),

    # Detalle
    path(
        "detalle/<int:id>/",
        detalle_semillero,
        name="detalle_semillero"
    ),

]