import django_filters
from apps.todo.models import Card


class CardFilter(django_filters.FilterSet):
    is_completed = django_filters.BooleanFilter()
    title = django_filters.CharFilter(lookup_expr="icontains")
    created_from = django_filters.DateTimeFilter(field_name="created_at", lookup_expr="gte")
    created_to = django_filters.DateTimeFilter(field_name="created_at", lookup_expr="lte")

    class Meta:
        model = Card
        fields = ["is_completed", "title", "created_from", "created_to"]