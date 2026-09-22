from django import forms
from django.contrib.auth.forms import PasswordResetForm

from academico.models import Programa
from users.models import Docente, Estudiante, Rol, Usuario



# ==========================================
# FORMULARIO DE USUARIO
# ==========================================

class UsuarioForm(forms.ModelForm):

    password = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(),
        required=False
    )

    TIPOS_DOCUMENTO = [
        ("", "Selecciona un tipo..."),
        ("CC", "Cédula de ciudadanía"),
        ("TI", "Tarjeta de identidad"),
        ("CE", "Cédula de extranjería"),
        ("PA", "Pasaporte"),
        ("PEP", "Permiso especial de permanencia"),
    ]

    tipo_documento = forms.ChoiceField(
        choices=TIPOS_DOCUMENTO,
        required=False,
        label="Tipo de documento",
    )

    # ------------------------------------------
    # CAMPOS EXTRA PARA ESTUDIANTE
    # ------------------------------------------

    codigo_estudiantil = forms.CharField(
        required=False,
        label="Código estudiantil"
    )

    programa = forms.ModelChoiceField(
        queryset=Programa.objects.filter(activo=True),
        required=False,
        label="Programa",
    )

    semestre = forms.IntegerField(
        required=False,
        min_value=1,
        max_value=20,
        label="Semestre"
    )

    promedio_acumulado = forms.DecimalField(
        required=False,
        min_value=0,
        max_value=5,
        max_digits=3,
        decimal_places=2,
        label="Promedio acumulado"
    )

    matricula_activa = forms.BooleanField(
        required=False,
        initial=True
    )

    proceso_disciplinario = forms.BooleanField(
        required=False,
        initial=False
    )

    estado_academico = forms.CharField(
        required=False
    )

    # ------------------------------------------
    # CAMPOS EXTRA PARA DOCENTE
    # ------------------------------------------

    TIPOS_VINCULACION = [
        ("", "Selecciona un tipo..."),
        ("Tiempo completo", "Tiempo completo"),
        ("Medio tiempo", "Medio tiempo"),
        ("Cátedra", "Cátedra"),
        ("Ocasional", "Ocasional"),
    ]

    programa_docente = forms.ModelChoiceField(
        queryset=Programa.objects.filter(activo=True),
        required=False,
        label="Programa (docente)",
    )

    tipo_docente = forms.ChoiceField(
        choices=TIPOS_VINCULACION,
        required=False,
        label="Tipo de vinculación",
    )

    class Meta:

        model = Usuario

        fields = [
            "nombres",
            "apellidos",
            "correo",
            "tipo_documento",
            "documento",
            "telefono",
            "password",
            "rol_fk",
        ]

        widgets = {
            "rol_fk": forms.Select(),
        }

        labels = {
            "rol_fk": "Rol",
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields["rol_fk"].queryset = Rol.objects.filter(
            activo=True
        )

        if self.instance.pk:

            # ------------------------------------------
            # DATOS DEL ESTUDIANTE
            # ------------------------------------------

            estudiante = getattr(
                self.instance,
                "estudiante",
                None
            )

            if estudiante:

                self.fields[
                    "codigo_estudiantil"
                ].initial = estudiante.codigo_estudiantil

                self.fields[
                    "programa"
                ].initial = estudiante.programa_id

                self.fields[
                    "semestre"
                ].initial = estudiante.semestre

                self.fields[
                    "promedio_acumulado"
                ].initial = estudiante.promedio_acumulado

                self.fields[
                    "matricula_activa"
                ].initial = estudiante.matricula_activa

                self.fields[
                    "proceso_disciplinario"
                ].initial = estudiante.proceso_disciplinario

                self.fields[
                    "estado_academico"
                ].initial = estudiante.estado_academico

            # ------------------------------------------
            # DATOS DEL DOCENTE
            # ------------------------------------------

            docente = getattr(
                self.instance,
                "docente",
                None
            )

            if docente:

                self.fields[
                    "programa_docente"
                ].initial = docente.programa_id

                self.fields[
                    "tipo_docente"
                ].initial = docente.tipo_docente

    def clean(self):

        cleaned = super().clean()

        rol = cleaned.get("rol_fk")

        if rol and rol.nombre == "Estudiante":

            if not cleaned.get("codigo_estudiantil"):

                self.add_error(
                    "codigo_estudiantil",
                    "Requerido para estudiantes."
                )

            if not cleaned.get("programa"):

                self.add_error(
                    "programa",
                    "Requerido para estudiantes."
                )

        if rol and rol.nombre == "Docente":

            if not cleaned.get("programa_docente"):

                self.add_error(
                    "programa_docente",
                    "Requerido para docentes."
                )

        return cleaned

    def save(self, commit=True):

        usuario = super().save(commit=False)

        password = self.cleaned_data.get("password")

        if password:

            usuario.set_password(password)

        elif not usuario.pk:

            usuario.set_unusable_password()

        if commit:

            usuario.save()

            self._guardar_datos_estudiante(usuario)

            self._guardar_datos_docente(usuario)

        return usuario

    def _guardar_datos_estudiante(self, usuario):

        if usuario.rol_fk.nombre != "Estudiante":

            return

        Estudiante.objects.update_or_create(

            usuario=usuario,

            defaults={

                "codigo_estudiantil":
                    self.cleaned_data.get(
                        "codigo_estudiantil"
                    ),

                "programa":
                    self.cleaned_data.get(
                        "programa"
                    ),

                "semestre":
                    self.cleaned_data.get(
                        "semestre"
                    ),

                "promedio_acumulado":
                    self.cleaned_data.get(
                        "promedio_acumulado"
                    ),

                "matricula_activa":
                    self.cleaned_data.get(
                        "matricula_activa",
                        True
                    ),

                "proceso_disciplinario":
                    self.cleaned_data.get(
                        "proceso_disciplinario",
                        False
                    ),

                "estado_academico":
                    self.cleaned_data.get(
                        "estado_academico"
                    ),
            },
        )

    def _guardar_datos_docente(self, usuario):

        if usuario.rol_fk.nombre != "Docente":

            return

        Docente.objects.update_or_create(

            usuario=usuario,

            defaults={

                "programa":
                    self.cleaned_data.get(
                        "programa_docente"
                    ),

                "tipo_docente":
                    self.cleaned_data.get(
                        "tipo_docente"
                    ),

                "activo": True,
            },
        )


# ==========================================
# REGISTRO DE ESTUDIANTE
# ==========================================

class RegistroEstudianteForm(forms.ModelForm):

    DOMINIO_INSTITUCIONAL = "@americana.edu.co"

    password = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(),
        min_length=6,
    )

    confirmar_password = forms.CharField(
        label="Confirmar contraseña",
        widget=forms.PasswordInput(),
    )

    codigo_estudiantil = forms.CharField(
        label="Código estudiantil"
    )

    programa = forms.ModelChoiceField(
        queryset=Programa.objects.filter(
            activo=True
        ),
        label="Programa académico",
    )

    # ------------------------------------------
    # DATOS ACADÉMICOS
    # ------------------------------------------

    semestre = forms.IntegerField(
        label="Semestre",
        min_value=1,
        max_value=20,
    )

    promedio_acumulado = forms.DecimalField(
        label="Promedio acumulado",
        min_value=0,
        max_value=5,
        max_digits=3,
        decimal_places=2,
    )

    class Meta:

        model = Usuario

        fields = [
            "nombres",
            "apellidos",
            "correo",
            "tipo_documento",
            "documento",
            "telefono",
        ]

        widgets = {

            "tipo_documento":
                forms.Select(
                    choices=UsuarioForm.TIPOS_DOCUMENTO
                ),

        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields[
            "programa"
        ].queryset = Programa.objects.select_related(
            "facultad"
        ).filter(
            activo=True
        )

        self.fields[
            "programa"
        ].label_from_instance = (
            lambda obj:
                f"{obj.nombre} ({obj.facultad.nombre})"
        )

    def clean_correo(self):

        correo = self.cleaned_data.get(
            "correo",
            ""
        )

        if not correo.lower().endswith(
            self.DOMINIO_INSTITUCIONAL
        ):

            raise forms.ValidationError(
                "Debes usar tu correo institucional "
                f"(que termine en {self.DOMINIO_INSTITUCIONAL})."
            )

        if Usuario.objects.filter(
            correo=correo
        ).exists():

            raise forms.ValidationError(
                "Ya existe una cuenta con este correo."
            )

        return correo

    def clean_documento(self):

        documento = self.cleaned_data.get(
            "documento"
        )

        if documento and Usuario.objects.filter(
            documento=documento
        ).exists():

            raise forms.ValidationError(
                "Ya existe una cuenta con este documento."
            )

        return documento

    def clean(self):

        cleaned = super().clean()

        password = cleaned.get("password")
        confirmar = cleaned.get(
            "confirmar_password"
        )

        if (
            password
            and confirmar
            and password != confirmar
        ):

            self.add_error(
                "confirmar_password",
                "Las contraseñas no coinciden."
            )

        codigo = cleaned.get(
            "codigo_estudiantil"
        )

        if (
            codigo
            and Estudiante.objects.filter(
                codigo_estudiantil=codigo
            ).exists()
        ):

            self.add_error(
                "codigo_estudiantil",
                "Este código estudiantil ya está registrado."
            )

        return cleaned

    def save(self, commit=True):

        usuario = super().save(
            commit=False
        )

        rol_estudiante = Rol.objects.filter(
            nombre="Estudiante"
        ).first()

        usuario.rol_fk = rol_estudiante

        # La cuenta queda pendiente
        # hasta que el coordinador la apruebe.
        usuario.activo = False

        usuario.set_password(
            self.cleaned_data["password"]
        )

        if commit:

            usuario.save()

            Estudiante.objects.create(

                usuario=usuario,

                codigo_estudiantil=
                    self.cleaned_data[
                        "codigo_estudiantil"
                    ],

                programa=
                    self.cleaned_data[
                        "programa"
                    ],

                semestre=
                    self.cleaned_data[
                        "semestre"
                    ],

                promedio_acumulado=
                    self.cleaned_data[
                        "promedio_acumulado"
                    ],

                matricula_activa=True,

            )

        return usuario

class UsuarioPasswordResetForm(PasswordResetForm):
    email_field_name = "correo"

    def get_users(self, email):
        usuarios = Usuario._default_manager.filter(
            correo__iexact=email,
            activo=True,
        )

        for usuario in usuarios:
            if usuario.has_usable_password():
                yield usuario

    def save(self, *args, **kwargs):
        kwargs.setdefault("domain_override", "127.0.0.1:8000")
        return super().save(*args, **kwargs)
