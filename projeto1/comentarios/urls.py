from django.urls import path
from . import views

urlpatterns = [
    path('', views.salvar_comentario, name='salvar_comentario'),]