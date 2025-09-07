from agendamento.models import Agendamento
from django import forms
from django_select2.forms import Select2Widget
from clientes.models import Cliente
from servicos.models import Servico
from django.utils import timezone

class CriarAgendamentoForm(forms.ModelForm):

    cliente = forms.ModelChoiceField(
        required=True,
        queryset=Cliente.objects.all(),
        widget=Select2Widget(
            attrs={
                'class': 'form-control select2-widget',
                'data-placeholder': 'Selecione o cliente'
            }, 
        ),
    )

    servico = forms.ModelChoiceField(
        required=True,
        queryset=Servico.objects.all(),
        widget=Select2Widget(
            attrs={
                'class': 'form-control select2-widget',
                'data-placeholder': 'Selecione o serviço'
            }
        )
    )

    data_hora = forms.DateTimeField(
        widget=forms.DateTimeInput(
            attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }
        )
    )

    class Meta:
        model = Agendamento
        fields = ['cliente', 'servico', 'data_hora', 'status']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance.pk:
            self.initial['data_hora'] = self.instance.data_hora.strftime("%Y-%m-%dT%H:%M")

        if self.instance.pk is None:
            self.fields['status'].choices = [('ativo', 'Ativo')]
        else:
            self.fields['status'].choices = Agendamento.STATUS_CHOICES
            
    def clean_data_hora(self):
        data_agendamento = self.cleaned_data.get('data_hora')
        data_agora = timezone.now()

        if data_agendamento < data_agora:
            self.add_error('data_hora', 'Insira uma data válida.')
        return data_agendamento
    
    def clean_status(self):
        status = self.cleaned_data.get('status')
        
        if self.instance.pk is None and status != 'ativo':
            self.add_error('status', 'Insira um status válido.')
        return status
    
    def clean(self):
        cleaned_data = super().clean()
        cliente = cleaned_data.get('cliente')
        data_hora = cleaned_data.get('data_hora')

        verificacao = Agendamento.objects.all().filter(cliente=cliente, data_hora=data_hora).exclude(pk=self.instance.pk).exists()

        if verificacao:
            self.add_error('data_hora', 'Já existe um agendamento nessa data.')
