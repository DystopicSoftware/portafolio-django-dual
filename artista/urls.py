from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_artista, name='inicio_artista'),
]