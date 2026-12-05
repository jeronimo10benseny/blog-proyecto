from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm, ProfileForm, RegisterForm
from .models import Post, Profile, Topic


def index(request):
    """Muestra la página principal con publicaciones recientes."""
    recent_posts = (
        Post.objects
        .select_related("author")
        .all()[:5]
    )

    context = {
        "recent_posts": recent_posts,
    }

    return render(request, "blog/index.html", context)


def topics(request):
    """Muestra los temas con su cantidad de entradas."""
    topics = (
        Topic.objects
        .annotate(cantidad_entries=Count("entry"))
        .order_by("date_added")
    )

    context = {
        "topics": topics,
    }

    return render(request, "blog/topics.html", context)


def topic(request, topic_id):
    """Muestra un tema y todas sus entradas."""
    topic = get_object_or_404(
        Topic,
        id=topic_id,
    )

    entries = topic.entry_set.order_by(
        "-date_added"
    )

    context = {
        "topic": topic,
        "entries": entries,
    }

    return render(
        request,
        "blog/topic.html",
        context,
    )


def post_list(request):
    """Muestra y permite buscar publicaciones."""
    posts = (
        Post.objects
        .select_related("author")
        .all()
    )

    search = request.GET.get(
        "q",
        "",
    ).strip()

    if search:
        posts = posts.filter(
            Q(title__icontains=search)
            | Q(content__icontains=search)
            | Q(author__username__icontains=search)
        )

    context = {
        "posts": posts,
        "search": search,
    }

    return render(
        request,
        "blog/post_list.html",
        context,
    )


def post_detail(request, post_id):
    """Muestra una publicación individual."""
    post = get_object_or_404(
        Post.objects.select_related("author"),
        id=post_id,
    )

    context = {
        "post": post,
    }

    return render(
        request,
        "blog/post_detail.html",
        context,
    )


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

            messages.success(
                request,
                "La publicación fue creada correctamente.",
            )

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

    return render(
        request,
        "blog/post_form.html",
        context,
    )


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

            messages.success(
                request,
                "Los cambios fueron guardados correctamente.",
            )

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

    return render(
        request,
        "blog/post_form.html",
        context,
    )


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

        messages.success(
            request,
            "La publicación fue eliminada.",
        )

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
    """Registra un usuario e inicia su sesión."""
    if request.user.is_authenticated:
        return redirect("blog:post_list")

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()

            Profile.objects.get_or_create(
                user=user
            )

            login(request, user)

            messages.success(
                request,
                "Tu cuenta fue creada correctamente.",
            )

            return redirect("blog:post_list")
    else:
        form = RegisterForm()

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
    """Muestra el perfil del usuario autenticado."""
    user_profile, created = (
        Profile.objects.get_or_create(
            user=request.user
        )
    )

    context = {
        "profile": user_profile,
    }

    return render(
        request,
        "registration/profile.html",
        context,
    )


@login_required
def profile_update(request):
    """Permite editar el perfil del usuario autenticado."""
    user_profile, created = (
        Profile.objects.get_or_create(
            user=request.user
        )
    )

    if request.method == "POST":
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=user_profile,
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Tu perfil fue actualizado correctamente.",
            )

            return redirect("blog:profile")
    else:
        form = ProfileForm(
            instance=user_profile
        )

    context = {
        "form": form,
        "profile": user_profile,
    }

    return render(
        request,
        "registration/profile_form.html",
        context,
    )