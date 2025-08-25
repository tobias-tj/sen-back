import jwt
from datetime import datetime, timedelta
from django.conf import settings
from apps.users.models import Usuario

SECRET_KEY = settings.SECRET_KEY  # tu secret key

class JWTHelper:

    @staticmethod
    def generar_token(usuario_id, expiracion_horas=1):
        payload = {
            "user_id": usuario_id,
            "exp": datetime.utcnow() + timedelta(hours=expiracion_horas),
            "iat": datetime.utcnow(),
            "type": "access"
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
        return token

    @staticmethod
    def generar_refresh_token(usuario_id, expiracion_dias=7):
        payload = {
            "user_id": usuario_id,
            "exp": datetime.utcnow() + timedelta(days=expiracion_dias),
            "iat": datetime.utcnow(),
            "type": "refresh"
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
        return token

    @staticmethod
    def validar_token(token, tipo="access"):
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
            if payload.get("type") != tipo:
                return None, f"Token no es del tipo {tipo}"

            user_id = payload.get("user_id")
            usuario = Usuario.objects.get(id=user_id)
            return usuario, None
        except jwt.ExpiredSignatureError:
            return None, "Token expirado"
        except jwt.InvalidTokenError:
            return None, "Token inválido"
        except Usuario.DoesNotExist:
            return None, "Usuario no encontrado"

    @staticmethod
    def refresh_token(refresh_token):
        usuario, error = JWTHelper.validar_token(refresh_token, tipo="refresh")
        if error:
            return None, error
        # Genera un nuevo access token
        new_access_token = JWTHelper.generar_token(usuario.id)
        return new_access_token, None
