from django.urls import path

from .views import (
    administrar_usuarios,
    crear_usuario,
    editar_usuario,
    cambiar_estado_usuario,
)

urlpatterns = [

    path(
        "administrar/",
        administrar_usuarios,
        name="administrar_usuarios"
    ),

    path(
        "crear/",
        crear_usuario,
        name="crear_usuario"
    ),

    path(
        "editar/<int:id>/",
        editar_usuario,
        name="editar_usuario"
    ),

    path(
        "estado/<int:id>/",
        cambiar_estado_usuario,
        name="cambiar_estado_usuario"
    ),

]