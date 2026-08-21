from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib import messages

from .models import Semillero, SemilleroCoordinador
from .forms import SemilleroForm
from solicitudes.models import InscripcionSemillero


# ==========================================
# LISTAR SEMILLEROS (COORDINADOR)
# ==========================================

@login_required
def administrar_semilleros(request):

    if request.user.rol != "coordinador":
        return HttpResponseForbidden("No tienes permiso.")

    semilleros = Semillero.objects.select_related(
        "programa__facultad", "estado"
    ).prefetch_related("coordinadores__docente__usuario").order_by("nombre")

    for semillero in semilleros:
        principal = next(
            (c for c in semillero.coordinadores.all() if c.coordinador_principal and c.activo),
            None
        )
        semillero.docente_principal_nombre = (
            principal.docente.usuario.get_full_name() if principal else None
        )

    return render(
        request,
        "administrar_semilleros.html",
        {
            "semilleros": semilleros
        }
    )


# ==========================================
# Helper: guarda docente_principal + coordinadores_adicionales
# como registros de SemilleroCoordinador
# ==========================================

def _guardar_coordinadores(semillero, form):

    principal = form.cleaned_data.get("docente_principal")
    adicionales = form.cleaned_data.get("coordinadores_adicionales")

    # Desactiva los coordinadores actuales antes de reescribir
    SemilleroCoordinador.objects.filter(semillero=semillero, activo=True).update(activo=False)

    if principal:
        SemilleroCoordinador.objects.update_or_create(
            semillero=semillero,
            docente=principal,
            defaults={"coordinador_principal": True, "activo": True},
        )

    if adicionales:
        for docente in adicionales:
            SemilleroCoordinador.objects.update_or_create(
                semillero=semillero,
                docente=docente,
                defaults={"coordinador_principal": False, "activo": True},
            )


# ==========================================
# CREAR SEMILLERO
# ==========================================

@login_required
def crear_semillero(request):

    if request.user.rol != "coordinador":
        return HttpResponseForbidden("No tienes permiso.")

    if request.method == "POST":

        form = SemilleroForm(request.POST)

        if form.is_valid():

            semillero = form.save()
            _guardar_coordinadores(semillero, form)

            messages.success(
                request,
                "Semillero creado correctamente."
            )

            return redirect("administrar_semilleros")

    else:

        form = SemilleroForm()

    return render(
        request,
        "form_semillero.html",
        {
            "form": form,
            "titulo": "➕ Crear Semillero",
            "texto_boton": "Guardar"
        }
    )


# ==========================================
# EDITAR SEMILLERO
# ==========================================

@login_required
def editar_semillero(request, id):

    if request.user.rol != "coordinador":
        return HttpResponseForbidden("No tienes permiso.")

    semillero = get_object_or_404(
        Semillero,
        id_semillero=id
    )

    if request.method == "POST":

        form = SemilleroForm(
            request.POST,
            instance=semillero
        )

        if form.is_valid():

            semillero = form.save()
            _guardar_coordinadores(semillero, form)

            messages.success(
                request,
                "Semillero actualizado correctamente."
            )

            return redirect("administrar_semilleros")

    else:

        # Precarga el coordinador principal actual y los adicionales
        activos = SemilleroCoordinador.objects.filter(semillero=semillero, activo=True)
        principal = activos.filter(coordinador_principal=True).first()
        adicionales = activos.filter(coordinador_principal=False)

        form = SemilleroForm(
            instance=semillero,
            initial={
                "docente_principal": principal.docente if principal else None,
                "coordinadores_adicionales": [c.docente for c in adicionales],
            },
        )

    return render(
        request,
        "form_semillero.html",
        {
            "form": form,
            "semillero": semillero,
            "titulo": " Editar Semillero",
            "texto_boton": "Actualizar"
        }
    )


# ==========================================
# ELIMINAR SEMILLERO
# ==========================================

@login_required
def eliminar_semillero(request, id):

    if request.user.rol != "coordinador":
        return HttpResponseForbidden("No tienes permiso.")

    semillero = get_object_or_404(
        Semillero,
        id=id
    )

    if request.method == "POST":

        semillero.delete()

        messages.success(
            request,
            "Semillero eliminado correctamente."
        )

    return redirect("administrar_semilleros")


# ==========================================
# DETALLE DEL SEMILLERO
# ==========================================

ESTADO_CORTO_MAP = {
    "Pendiente": "pendiente",
    "Aprobada por coordinador": "aceptado",
    "Rechazada por coordinador": "rechazado",
}


@login_required
def detalle_semillero(request, id):

    semillero = get_object_or_404(
        Semillero.objects.select_related("programa__facultad", "estado"),
        pk=id
    )

    principal = SemilleroCoordinador.objects.filter(
        semillero=semillero, coordinador_principal=True, activo=True
    ).select_related("docente__usuario").first()

    semillero.docente_principal_nombre = (
        principal.docente.usuario.get_full_name() if principal else None
    )

    estado_inscripcion = None

    # Solo para estudiantes
    if request.user.rol == "estudiante":

        estudiante = getattr(request.user, "estudiante", None)

        if estudiante:
            inscripcion = InscripcionSemillero.objects.filter(
                estudiante=estudiante,
                semillero=semillero
            ).select_related("estado").first()

            if inscripcion:
                estado_inscripcion = ESTADO_CORTO_MAP.get(inscripcion.estado.nombre, "otro")

    return render(
        request,
        "detalle_semillero.html",
        {
            "semillero": semillero,
            "estado_inscripcion": estado_inscripcion,
        }
    )