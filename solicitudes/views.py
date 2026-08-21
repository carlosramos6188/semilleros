# ==========================================
# IMPORTS DJANGO
# ==========================================

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden, JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone


# ==========================================
# MODELOS
# ==========================================

from convocatorias.models import Convocatoria
from notificaciones.models import Notificacion
from semilleros_app.models import Semillero
from users.models import Usuario

from users.decorators import (
    solo_coordinador,
    solo_docente,
    solo_estudiante,
    acceso_denegado,
)

from .models import InscripcionSemillero, EstadoInscripcion


# ==========================================
# ESTADOS DE INSCRIPCIÓN
# ==========================================

ESTADO_PENDIENTE = "Pendiente"
ESTADO_ACEPTADO = "Aprobada por coordinador"
ESTADO_RECHAZADO = "Rechazada por coordinador"


ESTADO_CORTO_MAP = {
    ESTADO_PENDIENTE: "pendiente",
    ESTADO_ACEPTADO: "aceptado",
    ESTADO_RECHAZADO: "rechazado",
}


# ==========================================
# ROLES
# ==========================================

ROL_ESTUDIANTE = "Estudiante"
ROL_DOCENTE = "Docente"
ROL_COORDINADOR = "Coordinador Institucional"


# ==========================================
# FUNCIONES AUXILIARES
# ==========================================

def _get_estado(nombre):
    """
    Obtiene un estado de inscripción por su nombre.
    """
    return EstadoInscripcion.objects.filter(
        nombre=nombre,
        activo=True
    ).first()


def _get_convocatoria_activa():
    """
    Obtiene la convocatoria que actualmente está activa
    y cuya fecha se encuentra dentro del periodo permitido.
    """

    hoy = timezone.now().date()

    return Convocatoria.objects.filter(
        activa=True,
        fecha_inicio__lte=hoy,
        fecha_fin__gte=hoy
    ).order_by("-fecha_inicio").first()


# ==========================================
# DASHBOARD ESTUDIANTE
# ==========================================

@login_required
def dashboard(request):

    # Redirección según rol
    if request.user.rol == "coordinador":
        return redirect("dashboard_coordinador")

    if request.user.rol == "docente":
        return redirect("dashboard_docente")

    estudiante = getattr(request.user, "estudiante", None)

    # Todos los semilleros
    semilleros = list(
        Semillero.objects.select_related(
            "programa",
            "estado"
        )
    )

    # Inscripciones del estudiante
    if estudiante:

        inscripciones = (
            InscripcionSemillero.objects
            .filter(estudiante=estudiante)
            .select_related(
                "estado",
                "convocatoria"
            )
        )

        estados_por_semillero = {
            ins.semillero_id: ESTADO_CORTO_MAP.get(
                ins.estado.nombre,
                "otro"
            )
            for ins in inscripciones
        }

    else:

        estados_por_semillero = {}

    # Agregar estado de inscripción a cada semillero
    for semillero in semilleros:

        semillero.estado_inscripcion_actual = (
            estados_por_semillero.get(
                semillero.id_semillero
            )
        )

    # Convocatoria actualmente activa
    convocatoria_activa = _get_convocatoria_activa()

    return render(
        request,
        "dashboard_estudiante.html",
        {
            "semilleros": semilleros,
            "convocatoria_activa": convocatoria_activa,
        }
    )


# ==========================================
# DETALLE DEL SEMILLERO
# ==========================================

@login_required
def detalle_semillero(request, id):

    semillero = get_object_or_404(
        Semillero,
        pk=id
    )

    estado_inscripcion = None
    convocatoria_inscripcion = None

    estudiante = getattr(
        request.user,
        "estudiante",
        None
    )

    if estudiante:

        inscripcion = (
            InscripcionSemillero.objects
            .filter(
                estudiante=estudiante,
                semillero=semillero
            )
            .select_related(
                "estado",
                "convocatoria"
            )
            .order_by("-fecha_solicitud")
            .first()
        )

        if inscripcion:

            estado_inscripcion = inscripcion.estado.nombre

            convocatoria_inscripcion = (
                inscripcion.convocatoria
            )

    return render(
        request,
        "detalle_semillero.html",
        {
            "semillero": semillero,
            "estado_inscripcion": estado_inscripcion,
            "convocatoria_inscripcion": convocatoria_inscripcion,
        }
    )


# ==========================================
# INSCRIPCIÓN DEL ESTUDIANTE
# ==========================================

@login_required
def inscribirse(request, semillero_id):

    if request.method != "POST":

        return redirect("dashboard")

    # Solo estudiantes pueden inscribirse
    if request.user.rol != "estudiante":

        return JsonResponse({
            "estado": "error",
            "mensaje": "Solo los estudiantes pueden realizar inscripciones."
        })

    estudiante = getattr(
        request.user,
        "estudiante",
        None
    )

    if not estudiante:

        return JsonResponse({
            "estado": "error",
            "mensaje": "El usuario no tiene un perfil de estudiante."
        })

    # Buscar semillero
    semillero = get_object_or_404(
        Semillero,
        pk=semillero_id
    )

    # Buscar convocatoria activa
    convocatoria_activa = _get_convocatoria_activa()

    if not convocatoria_activa:

        return JsonResponse({
            "estado": "convocatoria_cerrada",
            "mensaje": "No existe una convocatoria activa actualmente."
        })

    # ==========================================
    # VERIFICAR SI YA PERTENECE A UN SEMILLERO
    # ==========================================

    pertenece = (
        InscripcionSemillero.objects
        .filter(
            estudiante=estudiante,
            estado__nombre=ESTADO_ACEPTADO
        )
        .exists()
    )

    if pertenece:

        return JsonResponse({
            "estado": "ya_pertenece",
            "mensaje": "El estudiante ya pertenece a un semillero."
        })

    # ==========================================
    # VERIFICAR DUPLICADO
    # ==========================================

    existe = (
        InscripcionSemillero.objects
        .filter(
            estudiante=estudiante,
            semillero=semillero,
            convocatoria=convocatoria_activa
        )
        .exists()
    )

    if existe:

        return JsonResponse({
            "estado": "existe",
            "mensaje": "Ya existe una solicitud para este semillero en esta convocatoria."
        })

    # ==========================================
    # OBTENER ESTADO PENDIENTE
    # ==========================================

    estado_pendiente = _get_estado(
        ESTADO_PENDIENTE
    )

    if not estado_pendiente:

        return JsonResponse({
            "estado": "error",
            "mensaje": "No existe el estado Pendiente en la base de datos."
        })

    # ==========================================
    # CREAR INSCRIPCIÓN
    # ==========================================

    InscripcionSemillero.objects.create(
        estudiante=estudiante,
        semillero=semillero,
        convocatoria=convocatoria_activa,
        estado=estado_pendiente,
    )

    return JsonResponse({
        "estado": "ok",
        "mensaje": "Solicitud enviada correctamente."
    })


# ==========================================
# GESTIONAR INSCRIPCIONES
# ==========================================

@login_required
def gestionar_inscripciones(request):

    if request.user.rol != "coordinador":

        return HttpResponseForbidden(
            "No tienes permiso para gestionar inscripciones."
        )

    # ==========================================
    # LISTADO DE INSCRIPCIONES
    # ==========================================

    inscripciones = (
        InscripcionSemillero.objects
        .select_related(
            "estudiante__usuario",
            "semillero",
            "estado",
            "convocatoria"
        )
        .order_by("-fecha_solicitud")
    )

    # Estado corto para el template
    for ins in inscripciones:

        ins.estado_corto = ESTADO_CORTO_MAP.get(
            ins.estado.nombre,
            "otro"
        )

    # ==========================================
    # ESTADÍSTICAS
    # ==========================================

    pendientes = (
        InscripcionSemillero.objects
        .filter(
            estado__nombre=ESTADO_PENDIENTE
        )
        .count()
    )

    aprobadas = (
        InscripcionSemillero.objects
        .filter(
            estado__nombre=ESTADO_ACEPTADO
        )
        .count()
    )

    rechazadas = (
        InscripcionSemillero.objects
        .filter(
            estado__nombre=ESTADO_RECHAZADO
        )
        .count()
    )

    total_semilleros = Semillero.objects.count()

    total_convocatorias = Convocatoria.objects.count()

    return render(
        request,
        "gestionar.html",
        {
            "inscripciones": inscripciones,

            "pendientes": pendientes,

            "aprobadas": aprobadas,

            "rechazadas": rechazadas,

            "total_semilleros": total_semilleros,

            "total_convocatorias": total_convocatorias,
        }
    )


# ==========================================
# APROBAR INSCRIPCIÓN
# ==========================================

@login_required
def aprobar(request, inscripcion_id):

    if request.method != "POST":

        return HttpResponseForbidden(
            "Método no permitido."
        )

    if request.user.rol != "coordinador":

        return HttpResponseForbidden(
            "No autorizado."
        )

    # ==========================================
    # BUSCAR INSCRIPCIÓN
    # ==========================================

    inscripcion = get_object_or_404(
        InscripcionSemillero,
        pk=inscripcion_id
    )

    # ==========================================
    # VERIFICAR QUE ESTÉ PENDIENTE
    # ==========================================

    if inscripcion.estado.nombre != ESTADO_PENDIENTE:

        messages.warning(
            request,
            "Esta solicitud ya fue procesada."
        )

        return redirect("gestionar")

    # ==========================================
    # OBTENER ESTADO APROBADO
    # ==========================================

    estado_aceptado = _get_estado(
        ESTADO_ACEPTADO
    )

    if not estado_aceptado:

        messages.error(
            request,
            "No existe el estado 'Aprobada por coordinador'."
        )

        return redirect("gestionar")

    # ==========================================
    # APROBAR LA INSCRIPCIÓN
    # ==========================================

    inscripcion.estado = estado_aceptado

    inscripcion.fecha_respuesta = timezone.now()

    # ==========================================
    # INICIAR PROCESO DOCUMENTAL
    # ==========================================

    inscripcion.estado_documental = "pendiente"

    inscripcion.observacion_documental = None
    inscripcion.fecha_carga_documento = None
    inscripcion.fecha_revision_documento = None
    inscripcion.fecha_oficializacion = None

    inscripcion.save(
        update_fields=[
            "estado",
            "fecha_respuesta",
            "estado_documental",
            "observacion_documental",
            "fecha_carga_documento",
            "fecha_revision_documento",
            "fecha_oficializacion",
        ]
    )

    # ==========================================
    # NOTIFICAR AL ESTUDIANTE
    # ==========================================

    usuario_estudiante = inscripcion.estudiante.usuario

    Notificacion.objects.create(
        usuario=usuario_estudiante,
        titulo="Inscripción aprobada",
        mensaje=(
            f"Tu solicitud para el semillero "
            f"'{inscripcion.semillero.nombre}' ha sido aprobada "
            "por el coordinador. Ahora debes continuar con el "
            "proceso de oficialización de la inscripción, "
            "firmando y cargando el documento correspondiente."
        ),
    )

    # ==========================================
    # MENSAJE AL COORDINADOR
    # ==========================================

    messages.success(
        request,
        "Inscripción aprobada correctamente. "
        "El estudiante ha sido notificado para continuar "
        "con el proceso de oficialización."
    )

    return redirect("gestionar")

@login_required
def rechazar(request, inscripcion_id):

    if request.method != "POST":

        return HttpResponseForbidden(
            "Método no permitido."
        )

    if request.user.rol != "coordinador":

        return HttpResponseForbidden(
            "No autorizado."
        )

    # Buscar inscripción
    inscripcion = get_object_or_404(
        InscripcionSemillero,
        pk=inscripcion_id
    )

    # ==========================================
    # VERIFICAR QUE ESTÉ PENDIENTE
    # ==========================================

    if inscripcion.estado.nombre != ESTADO_PENDIENTE:

        messages.warning(
            request,
            "Esta solicitud ya fue procesada."
        )

        return redirect("gestionar")

    # ==========================================
    # OBTENER ESTADO RECHAZADO
    # ==========================================

    estado_rechazado = _get_estado(
        ESTADO_RECHAZADO
    )

    if not estado_rechazado:

        messages.error(
            request,
            "No existe el estado 'Rechazada por coordinador'."
        )

        return redirect("gestionar")

    # ==========================================
    # RECHAZAR SOLAMENTE ESTA INSCRIPCIÓN
    # ==========================================

    inscripcion.estado = estado_rechazado

    inscripcion.fecha_respuesta = timezone.now()

    inscripcion.save(
        update_fields=[
            "estado",
            "fecha_respuesta"
        ]
    )

    messages.error(
        request,
        "Inscripción rechazada."
    )

    return redirect("gestionar")


# ==========================================
# CARGAR DOCUMENTO FIRMADO
# ==========================================

@login_required
def cargar_documento_firmado(request, inscripcion_id):

    if request.method != "POST":
        return HttpResponseForbidden(
            "Método no permitido."
        )

    # ==========================================
    # OBTENER ESTUDIANTE
    # ==========================================

    estudiante = getattr(
        request.user,
        "estudiante",
        None
    )

    if not estudiante:
        return HttpResponseForbidden(
            "Solo los estudiantes pueden realizar esta acción."
        )

    # ==========================================
    # BUSCAR INSCRIPCIÓN
    # ==========================================

    inscripcion = get_object_or_404(
        InscripcionSemillero,
        pk=inscripcion_id,
        estudiante=estudiante
    )

    # ==========================================
    # VERIFICAR ESTADO DOCUMENTAL
    # ==========================================

    estados_permitidos = [
        InscripcionSemillero.ESTADO_DOCUMENTAL_GENERADO,
        InscripcionSemillero.ESTADO_DOCUMENTAL_RECHAZADO,
    ]

    if inscripcion.estado_documental not in estados_permitidos:

        messages.warning(
            request,
            "En este momento no puedes cargar el documento."
        )

        return redirect(
            "oficializar_inscripcion",
            inscripcion_id=inscripcion.id_inscripcion
        )

    # ==========================================
    # VERIFICAR ARCHIVO
    # ==========================================

    documento = request.FILES.get(
        "documento_firmado"
    )

    if not documento:

        messages.error(
            request,
            "Debes seleccionar un documento PDF."
        )

        return redirect(
            "oficializar_inscripcion",
            inscripcion_id=inscripcion.id_inscripcion
        )

    # ==========================================
    # VALIDAR EXTENSIÓN
    # ==========================================

    nombre_archivo = documento.name.lower()

    if not nombre_archivo.endswith(".pdf"):

        messages.error(
            request,
            "El documento debe estar en formato PDF."
        )

        return redirect(
            "oficializar_inscripcion",
            inscripcion_id=inscripcion.id_inscripcion
        )

    # ==========================================
    # GUARDAR DOCUMENTO
    # ==========================================

    inscripcion.documento_firmado = documento

    inscripcion.estado_documental = (
        InscripcionSemillero.ESTADO_DOCUMENTAL_CARGADO
    )

    inscripcion.fecha_carga_documento = timezone.now()

    inscripcion.fecha_revision_documento = None

    inscripcion.observacion_documental = None

    inscripcion.fecha_oficializacion = None

    inscripcion.save(
        update_fields=[
            "documento_firmado",
            "estado_documental",
            "fecha_carga_documento",
            "fecha_revision_documento",
            "observacion_documental",
            "fecha_oficializacion",
        ]
    )

    # ==========================================
    # NOTIFICAR AL COORDINADOR
    # ==========================================

    # Buscar usuarios que tengan rol de coordinador
    coordinadores = Usuario.objects.filter(
        rol_fk__nombre="Coordinador Institucional",
        activo=True
    )

    for coordinador in coordinadores:

        Notificacion.objects.create(
            usuario=coordinador,
            titulo="Documento firmado cargado",
            mensaje=(
                f"El estudiante "
                f"{inscripcion.estudiante.usuario.nombres} "
                f"{inscripcion.estudiante.usuario.apellidos} "
                f"ha cargado el documento firmado de la "
                f"inscripción al semillero "
                f"'{inscripcion.semillero.nombre}'. "
                f"El documento está pendiente de revisión."
            ),
        )

    messages.success(
        request,
        "Documento firmado cargado correctamente. "
        "Ahora está pendiente de revisión por el coordinador."
    )

    return redirect(
        "oficializar_inscripcion",
        inscripcion_id=inscripcion.id_inscripcion
    )

# ==========================================
# APROBAR DOCUMENTO FIRMADO
# ==========================================

@login_required
def aprobar_documento(request, inscripcion_id):

    if request.method != "POST":
        return HttpResponseForbidden(
            "Método no permitido."
        )

    if request.user.rol != "coordinador":
        return HttpResponseForbidden(
            "No autorizado."
        )

    # ==========================================
    # BUSCAR INSCRIPCIÓN
    # ==========================================

    inscripcion = get_object_or_404(
        InscripcionSemillero.objects.select_related(
            "estudiante__usuario",
            "semillero",
        ),
        pk=inscripcion_id
    )

    # ==========================================
    # VERIFICAR DOCUMENTO CARGADO
    # ==========================================

    if (
        inscripcion.estado_documental
        != InscripcionSemillero.ESTADO_DOCUMENTAL_CARGADO
    ):

        messages.warning(
            request,
            "Este documento no está pendiente de revisión."
        )

        return redirect("dashboard_coordinador")

    # ==========================================
    # APROBAR DOCUMENTO
    # ==========================================

    inscripcion.estado_documental = (
        InscripcionSemillero.ESTADO_DOCUMENTAL_APROBADO
    )

    inscripcion.fecha_revision_documento = timezone.now()
    inscripcion.fecha_oficializacion = timezone.now()
    inscripcion.observacion_documental = None

    inscripcion.save(
        update_fields=[
            "estado_documental",
            "fecha_revision_documento",
            "fecha_oficializacion",
            "observacion_documental",
        ]
    )

    # ==========================================
    # NOTIFICAR AL ESTUDIANTE
    # ==========================================

    Notificacion.objects.create(
        usuario=inscripcion.estudiante.usuario,
        titulo="Documento aprobado",
        mensaje=(
            f"El documento firmado de tu inscripción al "
            f"semillero '{inscripcion.semillero.nombre}' "
            f"fue revisado y aprobado por el coordinador."
        ),
    )

    messages.success(
        request,
        "Documento firmado aprobado correctamente."
    )

    return redirect("dashboard_coordinador")


# ==========================================
# RECHAZAR DOCUMENTO FIRMADO
# ==========================================

@login_required
def rechazar_documento(request, inscripcion_id):

    if request.method != "POST":
        return HttpResponseForbidden(
            "Método no permitido."
        )

    if request.user.rol != "coordinador":
        return HttpResponseForbidden(
            "No autorizado."
        )

    # ==========================================
    # BUSCAR INSCRIPCIÓN
    # ==========================================

    inscripcion = get_object_or_404(
        InscripcionSemillero.objects.select_related(
            "estudiante__usuario",
            "semillero",
        ),
        pk=inscripcion_id
    )

    # ==========================================
    # VERIFICAR DOCUMENTO CARGADO
    # ==========================================

    if (
        inscripcion.estado_documental
        != InscripcionSemillero.ESTADO_DOCUMENTAL_CARGADO
    ):

        messages.warning(
            request,
            "Este documento no está pendiente de revisión."
        )

        return redirect("dashboard_coordinador")

    # ==========================================
    # OBTENER OBSERVACIÓN
    # ==========================================

    observacion = request.POST.get(
        "observacion_documental",
        ""
    ).strip()

    if not observacion:

        messages.error(
            request,
            "Debes indicar una observación para rechazar "
            "el documento."
        )

        return redirect("dashboard_coordinador")

    # ==========================================
    # RECHAZAR DOCUMENTO
    # ==========================================

    inscripcion.estado_documental = (
        InscripcionSemillero.ESTADO_DOCUMENTAL_RECHAZADO
    )

    inscripcion.fecha_revision_documento = timezone.now()
    inscripcion.fecha_oficializacion = None
    inscripcion.observacion_documental = observacion

    inscripcion.save(
        update_fields=[
            "estado_documental",
            "fecha_revision_documento",
            "fecha_oficializacion",
            "observacion_documental",
        ]
    )

    # ==========================================
    # NOTIFICAR AL ESTUDIANTE
    # ==========================================

    Notificacion.objects.create(
        usuario=inscripcion.estudiante.usuario,
        titulo="Documento rechazado",
        mensaje=(
            f"El documento firmado de tu inscripción al "
            f"semillero '{inscripcion.semillero.nombre}' "
            f"fue rechazado por el coordinador. "
            f"Observación: {observacion}"
        ),
    )

    messages.warning(
        request,
        "Documento rechazado correctamente."
    )

    return redirect("dashboard_coordinador")


# ==========================================
# OFICIALIZACIÓN DE INSCRIPCIÓN
# ==========================================

@login_required
def oficializar_inscripcion(request, inscripcion_id):

    # ==========================================
    # OBTENER ESTUDIANTE
    # ==========================================

    estudiante = getattr(
        request.user,
        "estudiante",
        None
    )

    if not estudiante:
        return HttpResponseForbidden(
            "Solo los estudiantes pueden acceder a esta página."
        )

    # ==========================================
    # BUSCAR INSCRIPCIÓN
    # ==========================================

    inscripcion = get_object_or_404(
        InscripcionSemillero.objects.select_related(
            "estudiante__usuario",
            "semillero",
            "convocatoria",
            "estado"
        ),
        pk=inscripcion_id,
        estudiante=estudiante
    )

    # ==========================================
    # VERIFICAR QUE LA INSCRIPCIÓN ESTÉ APROBADA
    # ==========================================

    if inscripcion.estado.nombre != ESTADO_ACEPTADO:

        messages.warning(
            request,
            "Esta inscripción todavía no ha sido aprobada por el coordinador."
        )

        return redirect("dashboard")

    # ==========================================
    # MOSTRAR PÁGINA DE OFICIALIZACIÓN
    # ==========================================

    return render(
        request,
        "solicitudes/oficializar_inscripcion.html",
        {
            "inscripcion": inscripcion,
        }
    )

# ==========================================
# DASHBOARD COORDINADOR
# ==========================================

@login_required
@solo_coordinador
def dashboard_coordinador(request):

    # ==========================================
    # ÚLTIMAS INSCRIPCIONES
    # ==========================================

    ultimas_inscripciones = (
        InscripcionSemillero.objects
        .select_related(
            "semillero",
            "estado",
            "convocatoria",
            "estudiante__usuario",
        )
        .order_by("-fecha_solicitud")[:5]
    )

    # ==========================================
    # DOCUMENTOS PENDIENTES DE REVISIÓN
    # ==========================================

    documentos_pendientes = (
        InscripcionSemillero.objects
        .filter(
            estado_documental=(
                InscripcionSemillero
                .ESTADO_DOCUMENTAL_CARGADO
            )
        )
        .select_related(
            "estudiante__usuario",
            "semillero",
            "convocatoria",
            "estado",
        )
        .order_by("-fecha_carga_documento")
    )

    # ==========================================
    # ESTADÍSTICAS DE SOLICITUDES
    # ==========================================

    pendientes = (
        InscripcionSemillero.objects
        .filter(
            estado__nombre=ESTADO_PENDIENTE
        )
        .count()
    )

    aprobadas = (
        InscripcionSemillero.objects
        .filter(
            estado__nombre=ESTADO_ACEPTADO
        )
        .count()
    )

    rechazadas = (
        InscripcionSemillero.objects
        .filter(
            estado__nombre=ESTADO_RECHAZADO
        )
        .count()
    )

    # ==========================================
    # CONTEXTO
    # ==========================================

    contexto = {

        # Totales
        "total_semilleros":
            Semillero.objects.count(),

        "total_usuarios":
            Usuario.objects.count(),

        "total_estudiantes":
            Usuario.objects.filter(
                rol_fk__nombre=ROL_ESTUDIANTE
            ).count(),

        "total_docentes":
            Usuario.objects.filter(
                rol_fk__nombre=ROL_DOCENTE
            ).count(),

        "total_coordinadores":
            Usuario.objects.filter(
                rol_fk__nombre=ROL_COORDINADOR
            ).count(),

        # Estados
        "pendientes":
            pendientes,

        "aprobadas":
            aprobadas,

        "rechazadas":
            rechazadas,

        "total_solicitudes":
            InscripcionSemillero.objects.count(),

        # Actividad reciente
        "ultimas_inscripciones":
            ultimas_inscripciones,

        # Documentos pendientes
        "documentos_pendientes":
            documentos_pendientes,

        # Gráfica
        "grafica_solicitudes": [
            pendientes,
            aprobadas,
            rechazadas,
        ],
    }

    return render(
        request,
        "dashboard_coordinador.html",
        contexto
    )
# ==========================================
# PERFIL DEL USUARIO
# ==========================================

@login_required
def perfil(request):

    usuario = request.user

    contexto = {
        "usuario": usuario,
    }

    # ==========================================
    # ESTUDIANTE
    # ==========================================

    if usuario.rol == "estudiante":

        estudiante = getattr(
            usuario,
            "estudiante",
            None
        )

        if estudiante:

            inscripciones = (
                InscripcionSemillero.objects
                .filter(
                    estudiante=estudiante
                )
                .select_related(
                    "estado",
                    "convocatoria",
                    "semillero"
                )
                .order_by("-fecha_solicitud")
            )

        else:

            inscripciones = (
                InscripcionSemillero.objects.none()
            )

        contexto.update({

            "inscripciones":
                inscripciones,

            "total":
                inscripciones.count(),

            "aprobadas":
                inscripciones.filter(
                    estado__nombre=ESTADO_ACEPTADO
                ).count(),

            "pendientes":
                inscripciones.filter(
                    estado__nombre=ESTADO_PENDIENTE
                ).count(),

            "rechazadas":
                inscripciones.filter(
                    estado__nombre=ESTADO_RECHAZADO
                ).count(),

        })

    # ==========================================
    # DOCENTE
    # ==========================================

    elif usuario.rol == "docente":

        docente = getattr(
            usuario,
            "docente",
            None
        )

        if docente:

            semilleros = (
                Semillero.objects
                .filter(
                    coordinadores__docente=docente,
                    coordinadores__activo=True,
                )
                .distinct()
            )

            total_estudiantes = (
                InscripcionSemillero.objects
                .filter(
                    semillero__coordinadores__docente=docente,
                    estado__nombre=ESTADO_ACEPTADO
                )
                .count()
            )

        else:

            semilleros = (
                Semillero.objects.none()
            )

            total_estudiantes = 0

        contexto.update({

            "semilleros":
                semilleros,

            "total_semilleros":
                semilleros.count(),

            "total_estudiantes":
                total_estudiantes,

        })

    # ==========================================
    # COORDINADOR
    # ==========================================

    elif usuario.rol == "coordinador":

        contexto.update({

            "total_semilleros":
                Semillero.objects.count(),

            "total_usuarios":
                Usuario.objects.count(),

            "total_docentes":
                Usuario.objects.filter(
                    rol_fk__nombre=ROL_DOCENTE
                ).count(),

            "total_estudiantes":
                Usuario.objects.filter(
                    rol_fk__nombre=ROL_ESTUDIANTE
                ).count(),

        })

    return render(
        request,
        "perfil.html",
        contexto
    )


# ==========================================
# DASHBOARD DOCENTE
# ==========================================

@login_required
@solo_docente
def dashboard_docente(request):

    docente = getattr(
        request.user,
        "docente",
        None
    )

    if docente:

        semilleros = (
            Semillero.objects
            .filter(
                coordinadores__docente=docente,
                coordinadores__activo=True,
            )
            .distinct()
        )

    else:

        semilleros = Semillero.objects.none()

    return render(
        request,
        "dashboard_docente.html",
        {
            "semilleros": semilleros,
        }
    )


# ==========================================
# ESTUDIANTES DEL SEMILLERO
# DOCENTE
# ==========================================

@login_required
@solo_docente
def estudiantes_semillero(request, semillero_id):

    semillero = get_object_or_404(
        Semillero,
        pk=semillero_id
    )

    docente = getattr(
        request.user,
        "docente",
        None
    )

    # ==========================================
    # SEGURIDAD
    # ==========================================

    es_coordinador_de_este = (
        semillero.coordinadores
        .filter(
            docente=docente,
            activo=True
        )
        .exists()
        if docente
        else False
    )

    if not es_coordinador_de_este:

        return acceso_denegado(request)

    # ==========================================
    # ESTUDIANTES APROBADOS
    # ==========================================

    inscripciones = (
        InscripcionSemillero.objects
        .filter(
            semillero=semillero,
            estado__nombre=ESTADO_ACEPTADO
        )
        .select_related(
            "estudiante__usuario",
            "estudiante__programa",
            "convocatoria",
            "estado"
        )
        .order_by(
            "estudiante__usuario__nombres",
            "estudiante__usuario__apellidos"
        )
    )

    return render(
        request,
        "estudiantes_semillero.html",
        {
            "semillero": semillero,
            "inscripciones": inscripciones,
        }
    )
