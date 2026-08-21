from django.shortcuts import render


def acceso_denegado(request):

    return render(
        request,
        "403.html",
        status=403
    )