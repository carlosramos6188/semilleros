from django.contrib import admin
from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = (
        "id_usuario",
        "nombres",
        "apellidos",
        "correo",
        "rol_fk",
        "activo",
        "fecha_creacion",
    )
    list_filter = ("rol_fk", "activo")
    search_fields = ("nombres", "apellidos", "correo", "documento")
    ordering = ("nombres", "apellidos")
    readonly_fields = ("fecha_creacion", "last_login")

    fieldsets = (
        (None, {
            "fields": ("correo", "password")
        }),
        ("Información personal", {
            "fields": ("tipo_documento", "documento", "nombres", "apellidos", "telefono")
        }),
        ("Rol y estado", {
            "fields": ("rol_fk", "activo")
        }),
        ("Fechas", {
            "fields": ("fecha_creacion", "last_login")
        }),
    )

    def get_fieldsets(self, request, obj=None):
        # Al crear un usuario nuevo desde el admin, no muestres el hash
        # de contraseña como si fuera editable en texto plano.
        if obj is None:
            return (
                (None, {"fields": ("correo", "nombres", "apellidos", "rol_fk", "activo")}),
            )
        return super().get_fieldsets(request, obj)