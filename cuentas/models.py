from django.conf import settings
from django.db import models


class DireccionEnvio(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='direcciones',
    )
    nombre_completo = models.CharField(max_length=150)
    telefono = models.CharField('teléfono', max_length=20)
    calle = models.CharField(max_length=200)
    piso = models.CharField(max_length=50, blank=True)
    cod_postal = models.CharField('código postal', max_length=10)
    ciudad = models.CharField(max_length=100)
    provincia = models.CharField(max_length=100)
    pais = models.CharField('país', max_length=100)

    def __str__(self):
        return f'{self.calle}, {self.ciudad}'
