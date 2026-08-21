from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render

from users.decorators import solo_coordinador

from .models import Auditoria


# ==========================================
# PANEL DE AUDITORÍA
# ==========================================

@login_required
@solo_coordinador
def lista_auditoria(request):

    buscar = request.GET.get("buscar", "")
    modulo = request.GET.get("modulo", "")
    accion = request.GET.get("accion", "")

    auditorias = Auditoria.objects.select_related(
        "usuario"
    ).order_by("-fecha")

    if buscar:
        auditorias = auditorias.filter(
            Q(usuario__correo__icontains=buscar)
            |
            Q(usuario__nombres__icontains=buscar)
            |
            Q(usuario__apellidos__icontains=buscar)
            |
            Q(tabla_afectada__icontains=buscar)
            |
            Q(accion__icontains=buscar)
            |
            Q(descripcion__icontains=buscar)
        )

    if modulo:
        auditorias = auditorias.filter(
            tabla_afectada=modulo
        )

    if accion:
        auditorias = auditorias.filter(
            accion=accion
        )

    modulos = Auditoria.objects.values_list(
        "tabla_afectada",
        flat=True
    ).distinct().order_by("tabla_afectada")

    acciones = Auditoria.objects.values_list(
        "accion",
        flat=True
    ).distinct().order_by("accion")

    return render(
        request,
        "auditoria/lista.html",
        {
            "auditorias": auditorias,
            "buscar": buscar,
            "modulo": modulo,
            "accion": accion,
            "modulos": modulos,
            "acciones": acciones,
        }
    )