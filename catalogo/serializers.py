from rest_framework import serializers

from .models import Consulta, Producto, Variante


class VarianteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Variante
        fields = ['id', 'talla', 'color', 'stock']


class ProductoSerializer(serializers.ModelSerializer):
    categoria = serializers.StringRelatedField()
    etiquetas = serializers.StringRelatedField(many=True)
    variantes = VarianteSerializer(many=True, read_only=True)

    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'descripcion', 'precio', 'categoria', 'etiquetas', 'imagen', 'variantes']


class ConsultaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consulta
        fields = ['nombre', 'email', 'asunto', 'numero_pedido', 'mensaje']

    def validate_mensaje(self, value):
        if 'http' in value.lower():
            raise serializers.ValidationError('No se permiten enlaces en el mensaje.')
        return value

    def validate(self, data):
        if data.get('asunto') == 'pedido' and not data.get('numero_pedido'):
            raise serializers.ValidationError({'numero_pedido': 'Indica el número de pedido.'})
        return data
