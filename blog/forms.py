from django import forms

from .models import Post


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
        """Evita títulos compuestos únicamente por espacios."""
        title = self.cleaned_data["title"].strip()

        if len(title) < 3:
            raise forms.ValidationError(
                "El título debe tener al menos 3 caracteres."
            )

        return title