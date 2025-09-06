from django.contrib import admin
from django.contrib.auth.models import User
from usuarios.forms import EditUserCreationForm

admin.site.unregister(User)

class UserAdmin(admin.ModelAdmin):
    form = EditUserCreationForm
    
admin.site.register(User, UserAdmin)
