from django.db.models import Prefetch
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import LineaPedido, Pedido
from .serializers import PedidoSerializer


class PedidoViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = PedidoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return self.request.user.pedidos.prefetch_related(
            Prefetch('lineas', queryset=LineaPedido.objects.select_related('variante__producto'))
        )
