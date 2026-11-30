from django.apps import AppConfig


class CatalogoConfig(AppConfig):
    name = 'catalogo'
    verbose_name = 'Catálogo'

    def ready(self):
        from . import signals