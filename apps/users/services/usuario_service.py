from ..repository.usuario_repository import UsuarioRepository
from shared.auth.jwt_helper import JWTHelper

class UsuarioService:
    def __init__(self):
        self.repo = UsuarioRepository()

    def login(self, email, password):
        usuario, error = self.repo.login(email, password)
        if error:
            return None, error

        # Generar access y refresh token
        access_token = JWTHelper.generar_token(usuario.id)
        refresh_token = JWTHelper.generar_refresh_token(usuario.id)

        user_data = {
            "nombre": usuario.nombre,
            "email": usuario.email,
            "rol" : usuario.rol_id
        }

        return {
            "tokens": {
                "access": access_token,
                "refresh": refresh_token
            },
            "user": user_data
        }, None

    def refresh_token(self, refresh_token):
        return JWTHelper.refresh_token(refresh_token)
