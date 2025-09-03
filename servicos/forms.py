from django import forms
from servicos.models import Servico

class CriarServicoForm(forms.ModelForm):
    class Meta:
        model = Servico
        fields = '__all__'
        required = True
        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'duracao': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'valor': forms.NumberInput(attrs={
                'class': 'form-control'
            })

        }

    def clean_nome(self):
        nome = self.cleaned_data.get('nome')

        if Servico.objects.filter(nome=nome):
            raise forms.ValidationError('Já existe um serviço cadastrado com esse nome')
        return nome

    