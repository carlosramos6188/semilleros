from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from django.contrib.auth.views import (
    PasswordResetView,
    PasswordResetConfirmView,
)
from .forms import (UsuarioForm,RegistroEstudianteForm,UsuarioPasswordResetForm,)

from notificaciones.models import Notificacion
from .models import Usuario


# ==========================================
# ADMINISTRAR USUARIOS
# ==========================================

@login_required
def administrar_usuarios(request):

    if request.user.rol != "coordinador":
        return HttpResponseForbidden("No tienes permiso.")

    usuarios = Usuario.objects.select_related("rol_fk").order_by("nombres", "apellidos")

    return render(
        request,
        "administrar_usuarios.html",
        {
            "usuarios": usuarios
        }
    )


# ==========================================
# CREAR USUARIO
# ==========================================

@login_required
def crear_usuario(request):

    if request.user.rol != "coordinador":
        return HttpResponseForbidden("No tienes permiso.")

    if request.method == "POST":

        form = UsuarioForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Usuario creado correctamente."
            )

            return redirect("administrar_usuarios")

    else:

        form = UsuarioForm()

    return render(
        request,
        "form_usuario.html",
        {
            "form": form,
            "titulo": "➕ Crear Usuario",
            "texto_boton": "Guardar"
        }
    )


# ==========================================
# EDITAR USUARIO
# ==========================================

@login_required
def editar_usuario(request, id):

    if request.user.rol != "coordinador":
        return HttpResponseForbidden("No tienes permiso.")

    usuario = get_object_or_404(
        Usuario,
        pk=id
    )

    if request.method == "POST":

        form = UsuarioForm(
            request.POST,
            instance=usuario
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Usuario actualizado correctamente."
            )

            return redirect("administrar_usuarios")

    else:

        form = UsuarioForm(
            instance=usuario
        )

        form.fields.pop("password")

    return render(
        request,
        "form_usuario.html",
        {
            "form": form,
            "titulo": "✏️ Editar Usuario",
            "texto_boton": "Actualizar"
        }
    )


# ==========================================
# ACTIVAR / DESACTIVAR
# ==========================================

@login_required
def cambiar_estado_usuario(request, id):

    if request.user.rol != "coordinador":
        return HttpResponseForbidden("No tienes permiso.")

    usuario = get_object_or_404(
        Usuario,
        pk=id
    )

    # Evitar que un coordinador se desactive a sí mismo
    if usuario == request.user:
        messages.error(
            request,
            "No puedes desactivar tu propio usuario."
        )
        return redirect("administrar_usuarios")

    usuario.activo = not usuario.activo
    usuario.save()

    if usuario.activo:
        messages.success(
            request,
            "Usuario activado correctamente."
        )
    else:
        messages.success(
            request,
            "Usuario desactivado correctamente."
        )

    return redirect("administrar_usuarios")

def registro_estudiante(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":

        form = RegistroEstudianteForm(request.POST)

        if form.is_valid():

            usuario = form.save()

            # ==========================================
            # NOTIFICAR A LOS COORDINADORES
            # ==========================================

            coordinadores = Usuario.objects.filter(
                rol_fk__nombre="Coordinador Institucional",
                activo=True
            )

            for coordinador in coordinadores:

                Notificacion.objects.create(
                    usuario=coordinador,
                    usuario_relacionado=usuario,
                    titulo="Nuevo registro de estudiante",
                    mensaje=(
                        f"{usuario.get_full_name()} se ha registrado "
                        "en SIGES y está pendiente de aprobación."
                    )
                )

            messages.success(
                request,
                "¡Registro exitoso! Tu cuenta quedó pendiente de aprobación. "
                "Un coordinador la activará pronto y podrás ingresar."
            )

            return redirect("login")

    else:

        form = RegistroEstudianteForm()

    return render(
        request,
        "registration/registro.html",
        {
            "form": form
        }
    )

# ==========================================
# RECUPERAR CONTRASEÑA
# ==========================================

class RecuperarContrasenaView(PasswordResetView):
    form_class = UsuarioPasswordResetForm
    email_field = "correo"
    template_name = "registration/password_reset_form.html"
    email_template_name = "registration/password_reset_email.txt"
    html_email_template_name = "registration/password_reset_email.html"
    success_url = "/accounts/password_reset/done/"

class ConfirmarRecuperacionContrasenaView(PasswordResetConfirmView):
    pass