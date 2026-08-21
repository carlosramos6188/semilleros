from django.urls import path

from .views import (
    lista_notificaciones,
    marcar_leida,
)


urlpatterns = [

    path(
        "",
        lista_notificaciones,
        name="lista_notificaciones"
    ),

    path(
        "leer/<int:id_notificacion>/",
        marcar_leida,
        name="marcar_notificacion_leida"
    ),

]