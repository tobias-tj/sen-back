from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from .repository.usuario_repository import UsuarioRepository
from .services.usuario_service import UsuarioService

usuario_repo = UsuarioRepository()
usuario_service = UsuarioService()

@api_view(['POST'])
def registrar_usuario(request):
    nombre = request.data.get('nombre')
    email = request.data.get('email')
    password = request.data.get('password')
    rol_id = request.data.get('rol_id')

    if not nombre or not email or not password or not rol_id:
        return Response({"error": "Faltan datos"}, status=status.HTTP_400_BAD_REQUEST)

    # Esto ya se ejecuta solo si todos los datos están presentes
    usuario, error = usuario_repo.registrar(nombre, email, password, rol_id)

    if error:
        return Response({"error": error}, status=status.HTTP_400_BAD_REQUEST)

    return Response({"msg": "Usuario creado correctamente"}, status=status.HTTP_201_CREATED)

@api_view(['POST'])
def login_usuario(request):
    email = request.data.get("email")
    password = request.data.get("password")

    if not email or not password:
        return Response({"error": "Faltan datos"}, status=status.HTTP_400_BAD_REQUEST)

    data, error = usuario_service.login(email, password)

    if error:
        return Response({"error": error}, status=status.HTTP_401_UNAUTHORIZED)

    return Response(data, status=status.HTTP_200_OK)

@api_view(['POST'])
def refresh_token(request):
    refresh_token = request.data.get("refresh_token")
    if not refresh_token:
        return Response({"error": "Falta refresh token"}, status=status.HTTP_400_BAD_REQUEST)

    new_access, error = usuario_service.refresh_token(refresh_token)
    if error:
        return Response({"error": error}, status=status.HTTP_401_UNAUTHORIZED)

    return Response({"access_token": new_access}, status=status.HTTP_200_OK)
