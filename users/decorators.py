from functools import wraps

from django.shortcuts import render


def acceso_denegado(request):

    return render(

        request,

        "403.html",

        status=403

    )


# ==========================================
# SOLO COORDINADOR
# ==========================================

def solo_coordinador(vista):

    @wraps(vista)
    def wrapper(request, *args, **kwargs):

        if request.user.rol != "coordinador":

            return acceso_denegado(request)

        return vista(request, *args, **kwargs)

    return wrapper


# ==========================================
# SOLO DOCENTE
# ==========================================

def solo_docente(vista):

    @wraps(vista)
    def wrapper(request, *args, **kwargs):

        if request.user.rol != "docente":

            return acceso_denegado(request)

        return vista(request, *args, **kwargs)

    return wrapper


# ==========================================
# SOLO ESTUDIANTE
# ==========================================

def solo_estudiante(vista):

    @wraps(vista)
    def wrapper(request, *args, **kwargs):

        if request.user.rol != "estudiante":

            return acceso_denegado(request)

        return vista(request, *args, **kwargs)

    return wrapper


# ==========================================
# DOCENTE O COORDINADOR
# ==========================================

def docente_o_coordinador(vista):

    @wraps(vista)
    def wrapper(request, *args, **kwargs):

        if request.user.rol not in [

            "docente",

            "coordinador"

        ]:

            return acceso_denegado(request)

        return vista(request, *args, **kwargs)

    return wrapper