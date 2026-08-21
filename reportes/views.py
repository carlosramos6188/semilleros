from collections import Counter

from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import HttpResponse
from django.shortcuts import render

from convocatorias.models import Convocatoria
from semilleros_app.models import Semillero, SemilleroCoordinador
from solicitudes.models import InscripcionSemillero
from users.decorators import docente_o_coordinador
from users.models import Docente

from .excel import generar_excel_estudiantes
from .pdf import generar_pdf_estudiantes

from auditoria.services import registrar_accion

ESTADO_ACEPTADO = "Aprobada por coordinador"


def _calcular_docente_principal(semilleros):
    for semillero in semilleros:
        principal = SemilleroCoordinador.objects.filter(
            semillero=semillero, coordinador_principal=True, activo=True
        ).select_related("docente__usuario").first()

        semillero.docente_principal_nombre = (
            principal.docente.usuario.get_full_name() if principal else "No asignado"
        )


# ==========================================
# MENÚ DE REPORTES
# ==========================================

@login_required
@docente_o_coordinador
def index_reportes(request):

    registrar_accion(
        request=request,
        usuario=request.user,
        modulo="Reportes",
        accion="Consultar",
        descripcion="Ingresó al módulo de reportes."
    )

    return render(
        request,
        "reportes/index.html"
    )


# ==========================================
# REPORTE ESTUDIANTES POR SEMILLERO
# ==========================================

@login_required
@docente_o_coordinador
def reporte_estudiantes_semillero(request):

    semilleros = Semillero.objects.select_related("programa__facultad")

    for semillero in semilleros:
        semillero.total_estudiantes = InscripcionSemillero.objects.filter(
            semillero=semillero,
            estado__nombre=ESTADO_ACEPTADO
        ).count()

    _calcular_docente_principal(semilleros)

    return render(
        request,
        "reportes/estudiantes_semillero.html",
        {
            "semilleros": semilleros,
        }
    )


# ==========================================
# EXPORTAR PDF
# ==========================================

@login_required
@docente_o_coordinador
def exportar_pdf_estudiantes(request):

    semilleros = Semillero.objects.select_related("programa__facultad")

    for semillero in semilleros:
        semillero.total_estudiantes = InscripcionSemillero.objects.filter(
            semillero=semillero,
            estado__nombre=ESTADO_ACEPTADO
        ).count()

    _calcular_docente_principal(semilleros)

    registrar_accion(
        request=request,
        usuario=request.user,
        modulo="Reportes",
        accion="Exportar PDF",
        descripcion="Exportó el reporte de estudiantes por semillero en formato PDF."
    )

    pdf = generar_pdf_estudiantes(semilleros)

    respuesta = HttpResponse(
        pdf,
        content_type="application/pdf"
    )

    respuesta["Content-Disposition"] = (
        'attachment; filename="reporte_estudiantes_semillero.pdf"'
    )

    return respuesta


# ==========================================
# EXPORTAR EXCEL
# ==========================================

@login_required
@docente_o_coordinador
def exportar_excel_estudiantes(request):

    semilleros = Semillero.objects.select_related("programa__facultad")

    for semillero in semilleros:
        semillero.total_estudiantes = InscripcionSemillero.objects.filter(
            semillero=semillero,
            estado__nombre=ESTADO_ACEPTADO
        ).count()

    _calcular_docente_principal(semilleros)

    registrar_accion(
        request=request,
        usuario=request.user,
        modulo="Reportes",
        accion="Exportar Excel",
        descripcion="Exportó el reporte de estudiantes por semillero en formato Excel."
    )

    excel = generar_excel_estudiantes(semilleros)

    respuesta = HttpResponse(
        excel,
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    respuesta["Content-Disposition"] = (
        'attachment; filename="reporte_estudiantes_semillero.xlsx"'
    )

    return respuesta


# ==========================================
# REPORTE SEMILLEROS POR FACULTAD
# ==========================================

@login_required
@docente_o_coordinador
def reporte_semilleros_facultad(request):

    semilleros = Semillero.objects.select_related("programa__facultad")

    conteo = Counter()

    for semillero in semilleros:
        conteo[semillero.programa.facultad.nombre] += 1

    facultades = []

    for facultad, cantidad in conteo.items():
        facultades.append({
            "facultad": facultad,
            "cantidad": cantidad,
        })

    return render(
        request,
        "reportes/semilleros_facultad.html",
        {
            "facultades": facultades,
        }
    )


# ==========================================
# REPORTE INSCRIPCIONES POR CONVOCATORIA
# ==========================================

@login_required
@docente_o_coordinador
def reporte_inscripciones_convocatoria(request):

    convocatorias = (
        Convocatoria.objects
        .annotate(cantidad_inscripciones=Count("inscripciones"))
        .order_by("-fecha_inicio")
    )

    return render(
        request,
        "reportes/inscripciones_convocatoria.html",
        {
            "convocatorias": convocatorias,
        }
    )


# ==========================================
# REPORTE DOCENTES CON MÁS ESTUDIANTES
# ==========================================

@login_required
@docente_o_coordinador
def reporte_docentes_mas_estudiantes(request):

    docentes = Docente.objects.select_related("usuario")

    datos = []

    for docente in docentes:

        cantidad_estudiantes = InscripcionSemillero.objects.filter(
            semillero__coordinadores__docente=docente,
            semillero__coordinadores__activo=True,
            estado__nombre=ESTADO_ACEPTADO
        ).count()

        datos.append({
            "docente": docente,
            "cantidad_estudiantes": cantidad_estudiantes,
        })

    datos.sort(key=lambda x: x["cantidad_estudiantes"], reverse=True)

    return render(
        request,
        "reportes/docentes_mas_estudiantes.html",
        {
            "datos": datos,
        }
    )