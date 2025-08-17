from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from agendamento.models import Agendamento, ControleAgendamento


def atualizar_agendamentos():
    qtd_agendamento = Agendamento.objects.all().count()
    ControleAgendamento.objects.update(qtd_agendamento=qtd_agendamento)
    print(qtd_agendamento)

@receiver(post_save, sender=Agendamento)
def agendamento_post_save(sender, instance, **kwargs):
    atualizar_agendamentos()
   
 
@receiver(post_delete, sender=Agendamento)
def agendamento_post_delete(sender, instance, **kwargs):
    atualizar_agendamentos()
    