from rest_framework import serializers

from .models import LineaPedido, Pedido


class LineaPedidoSerializer(serializers.ModelSerializer):
    variante = serializers.StringRelatedField()

    class Meta:
        model = LineaPedido
        fields = ['variante', 'cantidad', 'precio_unitario']


class PedidoSerializer(serializers.ModelSerializer):
    lineas = LineaPedidoSerializer(many=True, read_only=True)

    class Meta:
        model = Pedido
        fields = ['id', 'estado', 'creado', 'lineas']
