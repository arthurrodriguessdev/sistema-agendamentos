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

        if Servico.objects.filter(nome__icontains=nome).exclude(pk=self.instance.pk).exists():
            self.add_error('nome', 'Já existe um serviço cadastrado com esse nome')
        return nome

    def clean_duracao(self):
        duracao = self.cleaned_data.get('duracao')

        if duracao <= 0:
            self.add_error('duracao', 'A duração deve ser maior que zero.')
        return duracao
    
    def clean_valor(self):
        valor = self.cleaned_data.get('valor')

        if valor <= 0:
            self.add_error('valor', 'O valor precisa ser maior que R$0.0')
        return valor
    
    def save(self, commit=True):
        instance = super().save(commit=False)
        instance.nome = instance.nome.capitalize()

        if commit:
            instance.full_clean()
            instance.save()
        return instance

    