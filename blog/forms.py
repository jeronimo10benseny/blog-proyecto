from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Post, Profile


class PostForm(forms.ModelForm):
    """Formulario para crear y editar publicaciones."""

    class Meta:
        model = Post
        fields = (
            "title",
            "content",
            "image",
        )
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "Título de la publicación",
                }
            ),
            "content": forms.Textarea(
                attrs={
                    "rows": 8,
                    "placeholder": "Escribí el contenido del post",
                }
            ),
        }

    def clean_title(self):
        """Evita títulos demasiado cortos o formados por espacios."""
        title = self.cleaned_data["title"].strip()

        if len(title) < 3:
            raise forms.ValidationError(
                "El título debe tener al menos 3 caracteres."
            )

        return title


class RegisterForm(UserCreationForm):
    """Formulario personalizado para registrar usuarios con email."""

    email = forms.EmailField(
        required=True,
        label="Correo electrónico",
        help_text="Ingresá una dirección de correo válida.",
    )

    class Meta:
        model = User
        fields = (
            "username",
            "email",
            "password1",
            "password2",
        )

    def clean_email(self):
        """Evita que dos usuarios utilicen el mismo email."""
        email = self.cleaned_data["email"].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Ya existe un usuario registrado con este email."
            )

        return email

    def save(self, commit=True):
        """Guarda el usuario junto con su email validado."""
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]

        if commit:
            user.save()

        return user


class ProfileForm(forms.ModelForm):
    """Formulario para editar la información adicional del perfil."""

    class Meta:
        model = Profile
        fields = (
            "biography",
            "website",
            "avatar",
        )
        widgets = {
            "biography": forms.Textarea(
                attrs={
                    "rows": 5,
                    "placeholder": "Contá algo sobre vos",
                }
            ),
            "website": forms.URLInput(
                attrs={
                    "placeholder": "https://ejemplo.com",
                }
            ),
        }

    def clean_biography(self):
        """Limpia espacios y limita la extensión de la biografía."""
        biography = self.cleaned_data["biography"].strip()

        if len(biography) > 500:
            raise forms.ValidationError(
                "La biografía no puede superar los 500 caracteres."
            )

        return biography

    def clean_avatar(self):
        """Limita el avatar a imágenes de hasta 3 MB."""
        avatar = self.cleaned_data.get("avatar")

        if avatar and avatar.size > 3 * 1024 * 1024:
            raise forms.ValidationError(
                "El avatar no puede superar los 3 MB."
            )

        return avatar