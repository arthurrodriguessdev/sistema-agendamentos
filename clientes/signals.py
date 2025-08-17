from django.dispatch import receiver
from django.db.models.signals import post_save, post_delete
from clientes.models import ControleCliente, Cliente

def atualizar_cliente():
    qtd_cliente = Cliente.objects.all().count()
    ControleCliente.objects.create(qtd_cliente=qtd_cliente)

    print(qtd_cliente)


@receiver(post_save, sender=Cliente)
def cliente_post_save(sender, instance, **kwargs):
    atualizar_cliente()


@receiver(post_delete, sender=Cliente)
def cliente_post_delete(sender, instance, **kwargs):
    atualizar_cliente()

