from django.urls import path
from .views import listar_fenomenos

urlpatterns = [
    path('fenomenos/', listar_fenomenos, name='listar_fenomenos'),
]
