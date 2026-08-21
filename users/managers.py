from django.contrib.auth.base_user import BaseUserManager


class UsuarioManager(BaseUserManager):
    """
    Manager para el modelo Usuario basado en AbstractBaseUser.
    El login se hace por 'correo' en vez de 'username'.
    """

    use_in_migrations = True

    def _create_user(self, correo, password, **extra_fields):

        if not correo:
            raise ValueError(
                "El usuario debe tener un correo electrónico."
            )

        correo = self.normalize_email(correo)

        user = self.model(
            correo=correo,
            **extra_fields
        )

        user.set_password(password)

        user.save(using=self._db)

        return user

    def create_user(self, correo, password=None, **extra_fields):

        extra_fields.setdefault("activo", True)

        return self._create_user(
            correo,
            password,
            **extra_fields
        )

    def create_superuser(self, correo, password=None, **extra_fields):

        from .models import Rol

        # Buscar el rol de Coordinador Institucional
        rol = Rol.objects.filter(
            nombre="Coordinador Institucional",
            activo=True
        ).first()

        if not rol:
            raise ValueError(
                "No existe el rol 'Coordinador Institucional' "
                "en la tabla rol."
            )

        extra_fields.setdefault("activo", True)
        extra_fields.setdefault("rol_fk", rol)

        return self._create_user(
            correo,
            password,
            **extra_fields
        )