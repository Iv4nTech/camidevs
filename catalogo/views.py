from django.contrib import messages
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.core.mail import send_mail
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView
from rest_framework import mixins, viewsets

from .forms import ContactoForm
from .models import Categoria, Consulta, Producto
from .serializers import ConsultaSerializer, ProductoSerializer

from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page


class InicioView(ListView):
    queryset = Producto.objects.filter(activo=True)
    context_object_name = 'productos'
    template_name = 'catalogo/inicio.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categorias'] = Categoria.objects.all()
        ids = self.request.session.get('vistos', [])
        productos = Producto.objects.filter(activo=True).in_bulk(ids)
        context['vistos'] = [productos[pk] for pk in ids if pk in productos]
        return context

class ContactoView(CreateView):
    form_class = ContactoForm
    template_name = 'catalogo/contacto.html'
    success_url = reverse_lazy('catalogo:contacto')

    def form_valid(self, form):
        response = super().form_valid(form)
        datos = form.cleaned_data
        send_mail(
            f'Contacto web: {datos["asunto"]}',
            f'De: {datos["nombre"]} ({datos["email"]})\n'
            f'Pedido: {datos["numero_pedido"]}\n\n'
            f'{datos["mensaje"]}',
            'web@camidevs.com',
            ['hola@camidevs.com'],
        )
        messages.success(self.request, 'Mensaje enviado. Te responderemos pronto.')
        return response


class ConsultasPendientesView(PermissionRequiredMixin, ListView):
    permission_required = 'catalogo.view_consulta'
    queryset = Consulta.objects.filter(leido=False)
    context_object_name = 'consultas'
    template_name = 'catalogo/consultas_pendientes.html'


class BuscarView(ListView):
    template_name = 'catalogo/buscar.html'
    context_object_name = 'productos'
    paginate_by = 4

    def get_queryset(self):
        productos = Producto.objects.filter(activo=True)
        q = self.request.GET.get('q', '')
        color = self.request.GET.get('color', '')

        if q:
            productos = productos.filter(nombre__icontains=q)
        if color:
            productos = productos.filter(variantes__color__icontains=color).distinct()

        return productos.select_related('categoria')

class TarjetaProductoView(DetailView):
    queryset = Producto.objects.filter(activo=True)
    template_name = 'catalogo/componentes.html#producto_card'

class DetalleProductoView(DetailView):
    queryset = Producto.objects.filter(activo=True)
    template_name = 'catalogo/detalle_producto.html'

    def get(self, request, *args, **kwargs):
        respuesta = super().get(request, *args, **kwargs)
        vistos = request.session.get('vistos', [])
        if self.object.pk in vistos:
            vistos.remove(self.object.pk)
        vistos.insert(0, self.object.pk)
        request.session['vistos'] = vistos[:4]
        return respuesta


@method_decorator(cache_page(60 * 5), name='list')
class ProductoViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = (
        Producto.objects.filter(activo=True)
        .select_related('categoria')
        .prefetch_related('etiquetas', 'variantes')
    )
    serializer_class = ProductoSerializer


class ConsultaViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = Consulta.objects.all()
    serializer_class = ConsultaSerializer
