from django.contrib import admin
from django.urls import path, include
from solicitudes.views import dashboard
from django.conf import settings
from django.conf.urls.static import static

from users.views import (
    registro_estudiante,
    RecuperarContrasenaView,
    ConfirmarRecuperacionContrasenaView,
)


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", dashboard, name="home"),
    path("dashboard/", dashboard, name="dashboard"),
    path("registro/", registro_estudiante, name="registro_estudiante"),
    path("solicitudes/", include("solicitudes.urls")),
    path("semilleros/", include("semilleros_app.urls")),
    path("users/", include("users.urls")),
    path("accounts/password_reset/",RecuperarContrasenaView.as_view(),name="password_reset",),
    path("accounts/reset/<uidb64>/<token>/",ConfirmarRecuperacionContrasenaView.as_view(),name="password_reset_confirm",),
    path("accounts/", include("django.contrib.auth.urls")),
    path("convocatorias/", include("convocatorias.urls")),
    path("reportes/", include("reportes.urls")),
    path("auditoria/", include("auditoria.urls")),
    path("notificaciones/", include("notificaciones.urls")),
    path("documentos/", include("documentos.urls")),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )