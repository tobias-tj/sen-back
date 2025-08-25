from django.urls import path, include
from apps.users.views import registrar_usuario, login_usuario, refresh_token

urlpatterns = [
    # Endpoints de usuarios
    path('api/registro/', registrar_usuario, name='registrar_usuario'),
    path('api/login/', login_usuario, name='login_usuario'),
    path('api/refresh-token/', refresh_token, name='refresh_token'),

    # Otros endpoints
    path('api/', include('apps.fenomenos.urls')),
    # ... después agregar apps asistencia, desplazamientos, pobreza, reportes
]
