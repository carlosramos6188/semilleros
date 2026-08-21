from django.urls import path

from .views import (
    dashboard,
    dashboard_coordinador,
    dashboard_docente,
    inscribirse,
    gestionar_inscripciones,
    aprobar,
    rechazar,
    estudiantes_semillero,
    perfil,
    oficializar_inscripcion,
    cargar_documento_firmado,
    aprobar_documento,
    rechazar_documento,
)


urlpatterns = [

    # ==========================================
    # DASHBOARD ESTUDIANTE
    # ==========================================

    path(
        "dashboard/",
        dashboard,
        name="dashboard"
    ),

    # ==========================================
    # DASHBOARD COORDINADOR
    # ==========================================

    path(
        "dashboard-coordinador/",
        dashboard_coordinador,
        name="dashboard_coordinador"
    ),

    # ==========================================
    # DASHBOARD DOCENTE
    # ==========================================

    path(
        "dashboard/docente/",
        dashboard_docente,
        name="dashboard_docente"
    ),

    # ==========================================
    # INSCRIPCIONES
    # ==========================================

    path(
        "inscribirse/<int:semillero_id>/",
        inscribirse,
        name="inscribirse"
    ),

    # ==========================================
    # GESTIÓN DE SOLICITUDES
    # ==========================================

    path(
        "gestionar/",
        gestionar_inscripciones,
        name="gestionar"
    ),

    path(
        "aprobar/<int:inscripcion_id>/",
        aprobar,
        name="aprobar"
    ),

    path(
        "rechazar/<int:inscripcion_id>/",
        rechazar,
        name="rechazar"
    ),

    # ==========================================
    # DOCENTE
    # ==========================================

    path(
        "docente/semillero/<int:semillero_id>/",
        estudiantes_semillero,
        name="estudiantes_semillero"
    ),

    # ==========================================
    # PERFIL
    # ==========================================

    path(
        "perfil/",
        perfil,
        name="perfil"
    ),

    # ==========================================
    # OFICIALIZACIÓN DE INSCRIPCIÓN
    # ==========================================

    path(
        "oficializar/<int:inscripcion_id>/",
        oficializar_inscripcion,
        name="oficializar_inscripcion"
    ),

    # ==========================================
    # CARGAR DOCUMENTO FIRMADO
    # ==========================================

    path(
        "oficializar/<int:inscripcion_id>/cargar-documento/",
        cargar_documento_firmado,
        name="cargar_documento_firmado"
    ),

    # ==========================================
    # REVISIÓN DE DOCUMENTOS
    # ==========================================

    path(
        "oficializar/<int:inscripcion_id>/aprobar-documento/",
        aprobar_documento,
        name="aprobar_documento"
    ),

    path(
        "oficializar/<int:inscripcion_id>/rechazar-documento/",
        rechazar_documento,
        name="rechazar_documento"
    ),

]