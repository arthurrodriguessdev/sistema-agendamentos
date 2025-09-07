from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

class EditUserCreationForm(UserCreationForm):
    first_name = forms.CharField(
        help_text='Informe o primeiro nome do usuário',
        label='Nome do usuário',
        required=True,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control'
            }
        )
    )

    def save(self, commit=True):
        instance = super().save(commit=False)
        instance.first_name = instance.first_name.title()

        if commit:
            instance.save()
        return instance
        
    
class EditAuthenticationForm(AuthenticationForm):
    username = forms.CharField(
        widget = forms.TextInput(attrs={
            'class': 'form-control'
        })
    )

    password = forms.CharField(
        widget = forms.PasswordInput(attrs={
            'class': 'form-control'
        })
    )