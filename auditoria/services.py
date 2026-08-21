from .models import Auditoria


def registrar_accion(
    request,
    usuario,
    modulo,
    accion,
    descripcion,
):
    ip = request.META.get("REMOTE_ADDR")
    navegador = request.META.get(
        "HTTP_USER_AGENT",
        "Desconocido"
    )

    # La tabla 'auditoria' del nuevo esquema no tiene columnas para ip/navegador,
    # así que los añadimos al texto de la descripción para no perder el dato.
    descripcion_completa = f"{descripcion} (IP: {ip}, Navegador: {navegador})"

    Auditoria.objects.create(
        usuario=usuario,
        tabla_afectada=modulo,
        accion=accion,
        descripcion=descripcion_completa,
    )