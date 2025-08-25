from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from apps.fenomenos.services.fenomeno_service import FenomenoService
from apps.fenomenos.serializers import FenomenoSerializer
from shared.auth.decorators import jwt_required

fenomeno_service = FenomenoService()

@api_view(['GET'])
@jwt_required
def listar_fenomenos(request):
    fenomenos, error = fenomeno_service.listar_fenomenos()

    if error:
        return Response({"error": error}, status=status.HTTP_400_BAD_REQUEST)

    serializer = FenomenoSerializer(fenomenos, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)