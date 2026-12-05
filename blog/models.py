from django.conf import settings
from django.db import models


class Topic(models.Model):
    """Un tema o categoría sobre el que escribe el usuario."""

    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Devuelve una representación en texto del modelo."""
        return self.text


class Entry(models.Model):
    """Una entrada o artículo específico vinculado a un Topic."""

    topic = models.ForeignKey(
        Topic,
        on_delete=models.CASCADE,
    )
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "entries"

    def __str__(self):
        """Devuelve los primeros 50 caracteres de la entrada."""
        if len(self.text) > 50:
            return f"{self.text[:50]}..."

        return self.text


class Post(models.Model):
    """Una publicación del blog creada por un usuario."""

    title = models.CharField(
        "título",
        max_length=200,
    )
    content = models.TextField("contenido")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts",
    )
    image = models.ImageField(
        "imagen",
        upload_to="posts/",
        blank=True,
        null=True,
    )
    created_at = models.DateTimeField(
        "fecha de creación",
        auto_now_add=True,
    )
    updated_at = models.DateTimeField(
        "última actualización",
        auto_now=True,
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "post"
        verbose_name_plural = "posts"

    def __str__(self):
        return self.title


class Profile(models.Model):
    """Información adicional asociada a un usuario."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    biography = models.TextField(
        "biografía",
        blank=True,
    )
    website = models.URLField(
        "sitio web",
        blank=True,
    )
    avatar = models.ImageField(
        "avatar",
        upload_to="avatars/",
        blank=True,
        null=True,
    )

    def __str__(self):
        return f"Perfil de {self.user.username}"