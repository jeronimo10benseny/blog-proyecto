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
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'

    def __str__(self):
        """Devuelve los primeros 50 caracteres de la entrada."""
        if len(self.text) > 50:
            return f"{self.text[:50]}..."
        return self.text