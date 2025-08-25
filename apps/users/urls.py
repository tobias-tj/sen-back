from django.urls import path
from .views import registrar_usuario, login_usuario

urlpatterns = [
    path('registro/', registrar_usuario, name='registrar_usuario'),
    path("login/", login_usuario, name="login_usuario"),

]
