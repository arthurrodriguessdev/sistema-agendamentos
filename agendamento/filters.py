import django_filters
from agendamento.models import Agendamento

class AgendamentoFilter(django_filters.FilterSet):
    status = django_filters.ChoiceFilter(
        choices=Agendamento.STATUS_CHOICES
    )

    class Meta:
        model = Agendamento
        fields = ['status']