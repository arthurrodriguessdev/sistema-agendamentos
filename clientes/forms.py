from django import forms
from clientes.models import Cliente

class CadastrarClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = '__all__'
        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
            }),
            'telefone': forms.TextInput(attrs={
                'class': 'form-control',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
            })
        }

    def clean_telefone(self):
        telefone = self.cleaned_data.get('telefone')

        if Cliente.objects.filter(telefone=telefone).exists():
            raise forms.ValidationError('Já existe um cliente cadastrado com esse número de telefone')
        return telefone
        
    def clean_email(self):
        email = self.cleaned_data.get('email')

        if Cliente.objects.filter(email=email).exists():
            raise forms.ValidationError('Já existe um cliente com esse e-mail cadastrado')
        return email