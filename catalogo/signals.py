from django.db.models.signals import post_delete, pre_save
from django.dispatch import receiver
from django.db import transaction
from .models import Producto


@receiver(post_delete, sender=Producto)
def borrar_imagen_del_producto(sender, instance, **kwargs):
    if instance.imagen:
        transaction.on_commit(lambda: instance.imagen.delete(save=False))

@receiver(pre_save, sender=Producto)
def borrar_imagen_anterior(sender, instance, raw, **kwargs):
    if raw or instance.pk is None:
        return
    anterior = sender.objects.filter(pk=instance.pk).first()
    if anterior and anterior.imagen and anterior.imagen != instance.imagen:
        transaction.on_commit(lambda: anterior.imagen.delete(save=False))