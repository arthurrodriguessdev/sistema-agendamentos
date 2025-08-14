from django.apps import AppConfig


class AgendaConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'agendamento'

    #Registrando signals
    def ready(self):
        import agendamento.signals 
