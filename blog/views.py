from django.db.models import Count
from django.shortcuts import render

from .models import Topic


def index(request):
    """La página de inicio para el blog."""
    return render(request, "blog/index.html")


def topics(request):
    """Muestra todos los temas con su cantidad de entradas."""
    topics = Topic.objects.annotate(
        cantidad_entries=Count("entry")
    ).order_by("date_added")

    context = {"topics": topics}

    return render(request, "blog/topics.html", context)


def topic(request, topic_id):
    """Muestra un tema y todas sus entradas."""
    topic = Topic.objects.get(id=topic_id)
    entries = topic.entry_set.order_by("-date_added")

    context = {
        "topic": topic,
        "entries": entries,
    }

    return render(request, "blog/topic.html", context)