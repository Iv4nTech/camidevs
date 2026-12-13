from django.contrib.auth.models import User
from django.test import TestCase


class PerfilTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.ana = User.objects.create_user('ana')

    def test_sin_sesion_redirige_al_login(self):
        respuesta = self.client.get('/perfil/')
        self.assertRedirects(respuesta, '/login/?next=/perfil/')

    def test_con_sesion_muestra_su_cuenta(self):
        self.client.force_login(self.ana)
        respuesta = self.client.get('/perfil/')
        self.assertContains(respuesta, 'Usuario: ana')
        self.assertContains(respuesta, 'Todavía no has hecho ningún pedido.')