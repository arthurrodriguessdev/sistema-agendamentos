from agendamento.models import Agendamento
from django import forms
from django_select2.forms import Select2Widget
from clientes.models import Cliente
from servicos.models import Servico

class CriarAgendamentoForm(forms.ModelForm):

    cliente = forms.ModelChoiceField(
        required=True,
        queryset=Cliente.objects.all(),
        widget=Select2Widget(
            attrs={
                'class': 'form-control select2-widget',
            }
        ),
        empty_label='testando'
    )

    servico = forms.ModelChoiceField(
        required=True,
        queryset=Servico.objects.all(),
        widget=Select2Widget(
            attrs={
                'class': 'form-control select2-widget',
            }
        ), 
        empty_label='testando2'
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