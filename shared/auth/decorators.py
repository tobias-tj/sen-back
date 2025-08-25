from functools import wraps
from rest_framework.response import Response
from rest_framework import status
from .jwt_helper import JWTHelper

def jwt_required(func):
    @wraps(func)
    def wrapper(request, *args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return Response({"error": "Autenticación requerida"}, status=status.HTTP_401_UNAUTHORIZED)

        token = auth_header.split(" ")[1]
        usuario, error = JWTHelper.validar_token(token)
        if error:
            return Response({"error": error}, status=status.HTTP_401_UNAUTHORIZED)

        request.user = usuario
        return func(request, *args, **kwargs)
    return wrapper
