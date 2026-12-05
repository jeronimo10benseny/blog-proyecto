from django.urls import path

from . import views


app_name = "blog"

urlpatterns = [
    path(
        "",
        views.index,
        name="index",
    ),
    path(
        "topics/",
        views.topics,
        name="topics",
    ),
    path(
        "topics/<int:topic_id>/",
        views.topic,
        name="topic",
    ),
    path(
        "posts/",
        views.post_list,
        name="post_list",
    ),
    path(
        "posts/nuevo/",
        views.post_create,
        name="post_create",
    ),
    path(
        "posts/<int:post_id>/",
        views.post_detail,
        name="post_detail",
    ),
    path(
        "posts/<int:post_id>/editar/",
        views.post_update,
        name="post_update",
    ),
    path(
        "posts/<int:post_id>/eliminar/",
        views.post_delete,
        name="post_delete",
    ),
    path(
        "registro/",
        views.register,
        name="register",
    ),
    path(
        "perfil/",
        views.profile,
        name="profile",
    ),
    path(
        "perfil/editar/",
        views.profile_update,
        name="profile_update",
    ),
]