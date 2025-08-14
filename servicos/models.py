from django.db import models

class Servico(models.Model):
    nome = models.CharField('Nome do serviço', max_length=200, blank=False)
    duracao = models.PositiveIntegerField('Duração (minutos)')
    valor = models.DecimalField('Valor', max_digits=8, decimal_places=2)

    def __str__(self):
        return self.nome[:1].upper() + self.nome[1:]
