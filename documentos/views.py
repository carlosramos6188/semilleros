# ============================================================
# IMPORTACIONES
# ============================================================

from io import BytesIO
from pathlib import Path

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.files.base import ContentFile
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect

from solicitudes.models import (
    InscripcionSemillero,
    EstadoInscripcion,
)


# ============================================================
# PLANTILLA F-IV-002
# ============================================================

PLANTILLA_F_IV_002 = (
    Path(settings.BASE_DIR)
    / "documentos"
    / "plantillas"
    / "F_IV_002.docx"
)


# ============================================================
# FUNCIONES AUXILIARES
# ============================================================

def obtener_estado_aceptado():
    """
    Obtiene el estado:
    'Aprobada por coordinador'
    """

    return (
        EstadoInscripcion.objects
        .filter(
            nombre="Aprobada por coordinador",
            activo=True
        )
        .first()
    )


# ============================================================
# GENERAR F-IV-002
# ============================================================

def generar_f_iv_002(inscripcion):
    """
    Genera una copia exacta y en blanco
    de la plantilla institucional F-IV-002.

    No modifica ninguna celda,
    texto, tabla, formato o diseño
    de la plantilla original.
    """

    if not PLANTILLA_F_IV_002.exists():

        raise FileNotFoundError(
            "No se encontró la plantilla F_IV_002.docx en: "
            f"{PLANTILLA_F_IV_002}"
        )

    with open(
        PLANTILLA_F_IV_002,
        "rb"
    ) as archivo:

        contenido = archivo.read()

    return BytesIO(contenido)


# ============================================================
# GENERAR DOCUMENTO DE INSCRIPCIÓN
# ============================================================

@login_required
def generar_documento_inscripcion(
    request,
    inscripcion_id
):
    """
    Genera el documento F-IV-002 para una inscripción
    aprobada por el coordinador.
    """

    # ========================================================
    # VERIFICAR ESTUDIANTE
    # ========================================================

    estudiante = getattr(
        request.user,
        "estudiante",
        None
    )

    if not estudiante:

        return HttpResponseForbidden(
            "Solo los estudiantes pueden generar "
            "el documento de inscripción."
        )

    # ========================================================
    # OBTENER INSCRIPCIÓN
    # ========================================================

    inscripcion = get_object_or_404(
        InscripcionSemillero.objects.select_related(
            "estudiante__usuario",
            "estudiante__programa",
            "semillero",
            "convocatoria",
            "estado",
        ),
        pk=inscripcion_id,
        estudiante=estudiante
    )

    # ========================================================
    # VERIFICAR ESTADO APROBADO
    # ========================================================

    estado_aceptado = obtener_estado_aceptado()

    if not estado_aceptado:

        messages.error(
            request,
            "No existe el estado "
            "'Aprobada por coordinador' "
            "en la base de datos."
        )

        return redirect(
            "oficializar_inscripcion",
            inscripcion_id=inscripcion.id_inscripcion
        )

    if (
        inscripcion.estado_id
        != estado_aceptado.id_estado_inscripcion
    ):

        messages.warning(
            request,
            "La inscripción todavía no ha sido "
            "aprobada por el coordinador."
        )

        return redirect(
            "oficializar_inscripcion",
            inscripcion_id=inscripcion.id_inscripcion
        )

    # ========================================================
    # EVITAR GENERAR DUPLICADOS
    # ========================================================

    if (
        inscripcion.documento_inscripcion
        and inscripcion.estado_documental
        in [
            InscripcionSemillero
            .ESTADO_DOCUMENTAL_GENERADO,

            InscripcionSemillero
            .ESTADO_DOCUMENTAL_CARGADO,

            InscripcionSemillero
            .ESTADO_DOCUMENTAL_APROBADO,
        ]
    ):

        messages.info(
            request,
            "El documento F-IV-002 ya fue generado."
        )

        return redirect(
            "oficializar_inscripcion",
            inscripcion_id=inscripcion.id_inscripcion
        )

    # ========================================================
    # GENERAR DOCUMENTO
    # ========================================================

    try:

        archivo = generar_f_iv_002(
            inscripcion
        )

    except FileNotFoundError as error:

        messages.error(
            request,
            str(error)
        )

        return redirect(
            "oficializar_inscripcion",
            inscripcion_id=inscripcion.id_inscripcion
        )

    except Exception as error:

        print(
            "ERROR F-IV-002:",
            repr(error)
        )

        messages.error(
            request,
            "Ocurrió un error al generar "
            "el documento F-IV-002."
        )

        return redirect(
            "oficializar_inscripcion",
            inscripcion_id=inscripcion.id_inscripcion
        )

    # ========================================================
    # NOMBRE DEL ARCHIVO
    # ========================================================

    nombre_archivo = "F_IV_002.docx"

    # ========================================================
    # GUARDAR DOCUMENTO
    # ========================================================

    inscripcion.documento_inscripcion.save(
        nombre_archivo,
        ContentFile(
            archivo.read()
        ),
        save=False
    )

    # ========================================================
    # ACTUALIZAR ESTADO DOCUMENTAL
    # ========================================================

    inscripcion.estado_documental = (
        InscripcionSemillero
        .ESTADO_DOCUMENTAL_GENERADO
    )

    inscripcion.fecha_oficializacion = None

    inscripcion.save(
        update_fields=[
            "documento_inscripcion",
            "estado_documental",
            "fecha_oficializacion",
        ]
    )

    # ========================================================
    # MENSAJE
    # ========================================================

    messages.success(
        request,
        "El documento F-IV-002 fue generado correctamente. "
        "Descárgalo, fírmalo y posteriormente cárgalo "
        "desde esta misma página."
    )

    # ========================================================
    # REGRESAR
    # ========================================================

    return redirect(
        "oficializar_inscripcion",
        inscripcion_id=inscripcion.id_inscripcion
    )