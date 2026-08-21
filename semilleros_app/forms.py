from django import forms

from academico.models import Programa
from users.models import Docente
from .models import Semillero, EstadoSemillero


class SemilleroForm(forms.ModelForm):

    # Estos dos no son campos del modelo Semillero (van en SemilleroCoordinador),
    # los manejamos manualmente en la vista después de guardar el formulario.
    docente_principal = forms.ModelChoiceField(
        queryset=Docente.objects.select_related("usuario").filter(activo=True),
        required=False,
        label="Docente responsable",
        empty_label="Seleccione un docente",
    )

    coordinadores_adicionales = forms.ModelMultipleChoiceField(
        queryset=Docente.objects.select_related("usuario").filter(activo=True),
        required=False,
        label="Coordinadores adicionales",
        widget=forms.SelectMultiple(attrs={"size": 5}),
    )

    class Meta:
        model = Semillero
        fields = [
            "nombre",
            "programa",
            "descripcion",
            "linea_investigacion",
            "justificacion",
            "estado",
        ]
        widgets = {
            "descripcion": forms.Textarea(attrs={"rows": 4}),
            "justificacion": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["programa"].queryset = Programa.objects.select_related(
            "facultad"
        ).filter(activo=True)
        self.fields["programa"].label_from_instance = (
            lambda obj: f"{obj.nombre} ({obj.facultad.nombre})"
        )

        self.fields["estado"].queryset = EstadoSemillero.objects.filter(activo=True)

        self.fields["docente_principal"].label_from_instance = (
            lambda obj: obj.usuario.get_full_name()
        )
        self.fields["coordinadores_adicionales"].label_from_instance = (
            lambda obj: obj.usuario.get_full_name()
        )