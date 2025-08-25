from rest_framework import serializers
from apps.fenomenos.models import Fenomeno

class FenomenoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fenomeno
        fields = ['id', 'tipo', 'descripcion']
