from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Notificacion


@login_required
def lista_notificaciones(request):

    notificaciones = Notificacion.objects.filter(
        usuario=request.user
    ).order_by("-fecha_creacion")

    return render(
        request,
        "notificaciones/lista.html",
        {
            "notificaciones": notificaciones,
        }
    )


@login_required
def marcar_leida(request, id_notificacion):

    notificacion = get_object_or_404(
        Notificacion,
        id_notificacion=id_notificacion,
        usuario=request.user
    )

    # Marcar como leída
    if notificacion.leida is False:

        notificacion.leida = True

        notificacion.save(
            update_fields=["leida"]
        )

    # Si la notificación está relacionada
    # con un usuario, llevar directamente
    # a su pantalla de edición.
    if notificacion.usuario_relacionado:

        return redirect(
            "editar_usuario",
            id=notificacion.usuario_relacionado.id_usuario
        )

    # Notificaciones sin usuario relacionado
    return redirect("lista_notificaciones")