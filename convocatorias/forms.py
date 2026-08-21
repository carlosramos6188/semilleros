from django import forms

from .models import Convocatoria


class ConvocatoriaForm(forms.ModelForm):

    class Meta:

        model = Convocatoria

        fields = [

            "nombre",

            "periodo_academico",

            "tipo_convocatoria",

            "fecha_inicio",

            "fecha_fin",

            "activa",

        ]

        widgets = {

            "fecha_inicio": forms.DateInput(
                attrs={"type": "date"}
            ),

            "fecha_fin": forms.DateInput(
                attrs={"type": "date"}
            ),

            "periodo_academico": forms.TextInput(
                attrs={"placeholder": "Ej: 2026-2"}
            ),

            "tipo_convocatoria": forms.TextInput(
                attrs={"placeholder": "Ej: Seed group, Movilidad, etc."}
            ),

        }

        labels = {
            "periodo_academico": "Periodo académico",
            "tipo_convocatoria": "Tipo de convocatoria",
            "activa": "¿Convocatoria activa?",
        }