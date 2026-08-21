from django.contrib.auth.decorators import login_required

from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from .models import Convocatoria
from .forms import ConvocatoriaForm


@login_required
def administrar_convocatorias(request):

    convocatorias = Convocatoria.objects.all()

    return render(

        request,

        "administrar_convocatorias.html",

        {

            "convocatorias": convocatorias

        }

    )


@login_required
def crear_convocatoria(request):

    if request.method == "POST":

        form = ConvocatoriaForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("administrar_convocatorias")

    else:

        form = ConvocatoriaForm()

    return render(

        request,

        "form_convocatoria.html",

        {

            "form": form,

            "titulo": "Nueva Convocatoria"

        }

    )


@login_required
def editar_convocatoria(request, id):

    convocatoria = get_object_or_404(

        Convocatoria,

        pk=id

    )

    if request.method == "POST":

        form = ConvocatoriaForm(

            request.POST,

            instance=convocatoria

        )

        if form.is_valid():

            form.save()

            return redirect("administrar_convocatorias")

    else:

        form = ConvocatoriaForm(

            instance=convocatoria

        )

    return render(

        request,

        "form_convocatoria.html",

        {

            "form": form,

            "titulo": "Editar Convocatoria"

        }

    )


@login_required
def eliminar_convocatoria(request, id):

    convocatoria = get_object_or_404(

        Convocatoria,

        pk=id

    )

    convocatoria.delete()

    return redirect("administrar_convocatorias")


@login_required
def cambiar_estado_convocatoria(request, id):

    convocatoria = get_object_or_404(
        Convocatoria,
        pk=id
    )

    if request.method == "POST":

        convocatoria.activa = not convocatoria.activa
        convocatoria.save()

    return redirect("administrar_convocatorias")