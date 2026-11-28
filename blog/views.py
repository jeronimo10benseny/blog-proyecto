from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post, Topic


def index(request):
    """Muestra la página principal del blog."""
    recent_posts = Post.objects.select_related("author")[:5]

    context = {
        "recent_posts": recent_posts,
    }

    return render(request, "blog/index.html", context)


def topics(request):
    """Muestra todos los temas con su cantidad de entradas."""
    topics = Topic.objects.annotate(
        cantidad_entries=Count("entry")
    ).order_by("date_added")

    context = {"topics": topics}

    return render(request, "blog/topics.html", context)


def topic(request, topic_id):
    """Muestra un tema y todas sus entradas."""
    topic = get_object_or_404(Topic, id=topic_id)
    entries = topic.entry_set.order_by("-date_added")

    context = {
        "topic": topic,
        "entries": entries,
    }

    return render(request, "blog/topic.html", context)


def post_list(request):
    """Muestra todas las publicaciones."""
    posts = Post.objects.select_related("author").all()

    context = {
        "posts": posts,
    }

    return render(request, "blog/post_list.html", context)


def post_detail(request, post_id):
    """Muestra una publicación individual."""
    post = get_object_or_404(
        Post.objects.select_related("author"),
        id=post_id,
    )

    context = {
        "post": post,
    }

    return render(request, "blog/post_detail.html", context)


@login_required
def post_create(request):
    """Permite crear una publicación."""
    if request.method == "POST":
        form = PostForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()

            return redirect(
                "blog:post_detail",
                post_id=post.id,
            )
    else:
        form = PostForm()

    context = {
        "form": form,
        "page_title": "Crear publicación",
        "submit_text": "Publicar",
    }

    return render(request, "blog/post_form.html", context)


@login_required
def post_update(request, post_id):
    """Permite editar una publicación propia."""
    post = get_object_or_404(
        Post,
        id=post_id,
        author=request.user,
    )

    if request.method == "POST":
        form = PostForm(
            request.POST,
            request.FILES,
            instance=post,
        )

        if form.is_valid():
            form.save()

            return redirect(
                "blog:post_detail",
                post_id=post.id,
            )
    else:
        form = PostForm(instance=post)

    context = {
        "form": form,
        "post": post,
        "page_title": "Editar publicación",
        "submit_text": "Guardar cambios",
    }

    return render(request, "blog/post_form.html", context)


@login_required
def post_delete(request, post_id):
    """Permite eliminar una publicación propia."""
    post = get_object_or_404(
        Post,
        id=post_id,
        author=request.user,
    )

    if request.method == "POST":
        post.delete()
        return redirect("blog:post_list")

    context = {
        "post": post,
    }

    return render(
        request,
        "blog/post_confirm_delete.html",
        context,
    )

def register(request):
    """Permite registrar un nuevo usuario."""
    if request.user.is_authenticated:
        return redirect("blog:post_list")

    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            return redirect("blog:post_list")
    else:
        form = UserCreationForm()

    context = {
        "form": form,
    }

    return render(
        request,
        "registration/register.html",
        context,
    )


@login_required
def profile(request):
    """Muestra la información básica del usuario autenticado."""
    return render(request, "registration/profile.html")