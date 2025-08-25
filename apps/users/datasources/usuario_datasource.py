from django.contrib.auth.hashers import make_password, check_password

from ..models import Usuario



class UsuarioDataSource:
    def crear_usuario(self, nombre, email, password, rol_id):
        return Usuario.objects.create(
            nombre=nombre,
            email=email,
            password=make_password(password),
            rol_id=rol_id
        )

    def obtener_por_email(self, email):
        try:
            return Usuario.objects.get(email=email)
        except Usuario.DoesNotExist:
            return None

    def listar_usuarios(self):
        return Usuario.objects.all()

    def validar_credenciales(self, email, password):
        try:
            usuario = Usuario.objects.get(email=email)
            if check_password(password, usuario.password):
                return usuario
            return None
        except Usuario.DoesNotExist:
            return None