from django.urls import path
from . import views

app_name = 'blog'
urlpatterns = [
    # Página de inicio
    path('', views.index, name='index'),
    # Página con todos los temas
    path('topics/', views.topics, name='topics'),
    # Página de detalle para un tema individual (ej. /topics/1/)
    path('topics/<int:topic_id>/', views.topic, name='topic'),
]