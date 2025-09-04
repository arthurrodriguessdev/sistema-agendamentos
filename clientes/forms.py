from django import forms
from clientes.models import Cliente

class CadastrarClienteForm(forms.ModelForm):
    nome = forms.CharField(
        required=True,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control'
            }
        )
    )

    class Meta:
        model = Cliente
        fields = ('nome', 'telefone', 'email')
        widgets = {
            'telefone': forms.TextInput(attrs={
                'class': 'form-control',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
            })
        }

    def clean(self):
        telefone = self.cleaned_data.get('telefone')
        email = self.cleaned_data.get('email')

        if Cliente.objects.filter(telefone=telefone).exists():
            self.add_error('telefone', 'Já existe um cliente cadastrado com esse número de telefone')

        if Cliente.objects.filter(email=email).exists():
            self.add_error('email', 'Já existe um cliente com esse e-mail cadastrado')

    def save(self, commit=True):
        cliente = super().save(commit=False)
        cliente.nome = cliente.nome.title()

        if commit:
            cliente.save()
        return cliente