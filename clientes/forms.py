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
        cleaned_data = super().clean()
        telefone = cleaned_data.get('telefone')
        email = cleaned_data.get('email')

        if telefone and Cliente.objects.filter(telefone=telefone).exclude(pk=self.instance.pk).exists():
            self.add_error('telefone', 'Já existe um cliente cadastrado com esse número de telefone.')

        if email and Cliente.objects.filter(email=email).exclude(pk=self.instance.pk).exists():
            self.add_error('email', 'Já existe um cliente com esse e-mail cadastrado.')

        if self.instance.pk is None:
            if not email or email.strip() == "":
                self.add_error('email', 'Adicione um e-mail válido.')
            
            if not telefone or telefone.strip() == "":
                self.add_error('telefone', 'Adicione um número de telefone válido.')

        return cleaned_data

    def save(self, commit=True):
        cliente = super().save(commit=False)
        cliente.nome = cliente.nome.title()
        cliente.telefone = cliente.telefone.strip()
        cliente.email = cliente.email.strip().lower()

        if commit:
            cliente.full_clean()
            cliente.save()
        return cliente