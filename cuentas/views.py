from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Prefetch
from django.shortcuts import render, redirect
from django.views.generic import ListView
from django.contrib.auth.views import LoginView
from pedidos.models import LineaPedido

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .forms import RegistroForm
from .serializers import DireccionEnvioSerializer


def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            messages.success(request, f'¡Bienvenido, {usuario.username}!')
            return redirect('catalogo:inicio')
    else:
        form = RegistroForm()

    return render(request, 'cuentas/registro.html', {'form': form})


class PerfilView(LoginRequiredMixin, ListView):
    template_name = 'cuentas/perfil.html'
    context_object_name = 'pedidos'

    def get_queryset(self):
        return (
            self.request.user.pedidos
            .select_related('factura')
            .prefetch_related(
                Prefetch('lineas', queryset=LineaPedido.objects.select_related('variante__producto'))
            )
        )

class EntrarView(LoginView):
    def form_valid(self, form):
        respuesta = super().form_valid(form)
        if not self.request.POST.get('recordarme'):
            self.request.session.set_expiry(0)
        return respuesta


class DireccionEnvioViewSet(viewsets.ModelViewSet):
    serializer_class = DireccionEnvioSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return self.request.user.direcciones.all()

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)
