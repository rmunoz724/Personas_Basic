from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar, name='listar'),
    path('crear/', views.crear, name='crear'),
    path('editar/<str:rut>/', views.editar, name='editar'),
    path('eliminar/<str:rut>/', views.eliminar, name='eliminar'),
]
