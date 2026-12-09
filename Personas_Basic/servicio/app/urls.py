from django.urls import path
from .api import personas, persona

urlpatterns = [
    path('api/personas/', personas),
    path('api/personas/<str:rut>/', persona),
]
