from django.db import models
from django.utils import timezone
from clientes.models import Cliente
from servicos.models import Servico
    
class Agendamento(models.Model):
    STATUS_CHOICES = [
        ('null', '---------'),
        ('ativo', 'Ativo'),
        ('concluido', 'Concluído'),
        ('cancelado', 'Cancelado')
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, related_name='cliente_agendamentos')
    servico = models.ForeignKey(Servico, on_delete=models.PROTECT, related_name='servico_agendamentos')
    data_hora = models.DateTimeField('Data e hora')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='ativo')
    data_criacao = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'{self.cliente} - {self.servico} em {self.data_hora.strftime("%d/%m/%Y %H:%M")}'
    

class ControleAgendamento(models.Model):
    qtd_agendamento = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.qtd_agendamento

    #Ordenação por ordem de criação
    class Meta:
        ordering = ['-created_at']

