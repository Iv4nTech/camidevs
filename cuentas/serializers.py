from rest_framework import serializers

from .models import DireccionEnvio


class DireccionEnvioSerializer(serializers.ModelSerializer):
    class Meta:
        model = DireccionEnvio
        fields = ['id', 'nombre_completo', 'telefono', 'calle', 'piso', 'cod_postal', 'ciudad', 'provincia', 'pais']
