from django.db import models

class Cliente(models.Model):
    nome = models.CharField('Nome', max_length=200, blank=False)
    telefone = models.CharField('Telefone', max_length=20, blank=False)
    email = models.EmailField('E-mail', blank=True, null=True, unique=True)

    def __str__(self):
        return self.nome
    
class ControleCliente(models.Model):
    qtd_cliente = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.qtd_cliente

    class Meta:
        ordering = ['-created_at']
