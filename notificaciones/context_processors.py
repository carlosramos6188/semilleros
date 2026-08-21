from .models import Notificacion


def notificaciones_context(request):

    if not request.user.is_authenticated:
        return {
            "notificaciones_navbar": [],
            "notificaciones_no_leidas": 0,
        }

    notificaciones = Notificacion.objects.filter(
        usuario=request.user
    ).order_by("-fecha_creacion")[:5]

    no_leidas = Notificacion.objects.filter(
        usuario=request.user,
        leida=False
    ).count()

    return {
        "notificaciones_navbar": notificaciones,
        "notificaciones_no_leidas": no_leidas,
    }