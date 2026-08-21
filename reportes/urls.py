from django.urls import path
from .views import (
    index_reportes,
    reporte_estudiantes_semillero,
    reporte_semilleros_facultad,
    reporte_inscripciones_convocatoria,
    reporte_docentes_mas_estudiantes,
    exportar_pdf_estudiantes,
    exportar_excel_estudiantes,
)
urlpatterns = [
    # ==========================================
    # PANEL PRINCIPAL DE REPORTES
    # ==========================================
    path(
        "",
        index_reportes,
        name="reportes"
    ),
    # ==========================================
    # REPORTE DE ESTUDIANTES POR SEMILLERO
    # ==========================================
    path(
        "estudiantes-semillero/",
        reporte_estudiantes_semillero,
        name="reporte_estudiantes_semillero"
    ),
    # ==========================================
    # EXPORTAR PDF / EXCEL
    # ==========================================
    path(
        "estudiantes-semillero/pdf/",
        exportar_pdf_estudiantes,
        name="exportar_pdf_estudiantes"
    ),
    path(
        "estudiantes-semillero/excel/",
        exportar_excel_estudiantes,
        name="exportar_excel_estudiantes"
    ),
    # ==========================================
    # REPORTE DE SEMILLEROS POR FACULTAD
    # ==========================================
    path(
        "semilleros-facultad/",
        reporte_semilleros_facultad,
        name="reporte_semilleros_facultad"
    ),
    # ==========================================
    # REPORTE DE INSCRIPCIONES POR CONVOCATORIA
    # ==========================================
    path(
        "inscripciones-convocatoria/",
        reporte_inscripciones_convocatoria,
        name="reporte_inscripciones_convocatoria"
    ),
    # ==========================================
    # REPORTE DE DOCENTES CON MÁS ESTUDIANTES
    # ==========================================
    path(
        "docentes-mas-estudiantes/",
        reporte_docentes_mas_estudiantes,
        name="reporte_docentes_mas_estudiantes"
    ),
]