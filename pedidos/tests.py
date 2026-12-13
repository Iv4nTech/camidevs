
from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import Pedido


class PedidosAPITests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.ana = User.objects.create_user('ana', password='camisetas2026')
        cls.luis = User.objects.create_user('luis')
        cls.pedido = Pedido.objects.create(usuario=cls.ana)

    def test_sin_token_da_401(self):
        respuesta = self.client.get('/api/pedidos/')
        self.assertEqual(respuesta.status_code, 401)

    def test_con_token_ve_sus_pedidos(self):
        respuesta = self.client.post(
            '/api/token/', {'username': 'ana', 'password': 'camisetas2026'}, format='json'
        )
        token = respuesta.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        respuesta = self.client.get('/api/pedidos/')
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(len(respuesta.data), 1)
        self.assertEqual(respuesta.data[0]['id'], self.pedido.pk)

    def test_no_ve_los_pedidos_de_otro(self):
        self.client.force_authenticate(user=self.luis)
        respuesta = self.client.get(f'/api/pedidos/{self.pedido.pk}/')
        self.assertEqual(respuesta.status_code, 404)