from django.test import TestCase

from django.core import mail
from django.core.cache import cache
from django.contrib.auth.models import User

from .models import Categoria, Producto, Consulta

class CatalogoTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        camisetas = Categoria.objects.create(nombre='Camisetas')
        cls.activo = Producto.objects.create(
            categoria=camisetas, nombre='Camiseta 404', precio='19.99'
        )
        Producto.objects.create(
            categoria=camisetas, nombre='Camiseta git push --force', precio='24.99'
        )
        cls.oculto = Producto.objects.create(
            categoria=camisetas, nombre='Camiseta oculta', precio='19.99', activo=False
        )
        cls.admin = User.objects.create_superuser('admin')

    def setUp(self):
        cache.clear()

    def test_muestra_los_productos_activos(self):
        respuesta = self.client.get('/')
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, 'Camiseta 404')

    def test_no_muestra_los_productos_ocultos(self):
        respuesta = self.client.get('/')
        self.assertNotContains(respuesta, 'Camiseta oculta')

    def test_un_producto_oculto_da_404(self):
        respuesta = self.client.get(f'/producto/{self.oculto.pk}/')
        self.assertEqual(respuesta.status_code, 404)

    def test_ocultar_desde_el_admin_lo_quita_de_la_portada(self):
        self.client.get('/')
        self.client.force_login(self.admin)
        self.client.post(
            '/admin/catalogo/producto/',
            {'action': 'ocultar', '_selected_action': [self.activo.pk]},
        )
        respuesta = self.client.get('/')
        self.assertNotContains(respuesta, 'Camiseta 404')

    def test_la_api_de_productos_hace_tres_consultas(self):
        with self.assertNumQueries(3):
            self.client.get('/api/productos/')

class ContactoTests(TestCase):
    def test_una_consulta_valida_se_guarda_y_avisa_al_equipo(self):
        datos = {
            'nombre': 'Ana',
            'email': 'ana@example.com',
            'asunto': 'otro',
            'mensaje': '¿Hacéis envíos a Canarias?',
        }
        respuesta = self.client.post('/contacto/', datos)
        self.assertRedirects(respuesta, '/contacto/')
        self.assertEqual(Consulta.objects.count(), 1)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].subject, 'Contacto web: otro')

    def test_un_mensaje_con_enlaces_no_se_guarda(self):
        datos = {
            'nombre': 'Ana',
            'email': 'ana@example.com',
            'asunto': 'otro',
            'mensaje': 'Visita http://ofertas.example.com',
        }
        respuesta = self.client.post('/contacto/', datos)
        self.assertContains(respuesta, 'No se permiten enlaces en el mensaje.')
        self.assertEqual(Consulta.objects.count(), 0)
        self.assertEqual(len(mail.outbox), 0)