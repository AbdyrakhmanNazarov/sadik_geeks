from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.exceptions import PermissionDenied
from .serializers import CardSerializer
from apps.todo.models import Card
from .pagination import CardPagination
from .filters import CardFilter


class CardViewSet(ModelViewSet):
    serializer_class = CardSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = CardPagination

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = CardFilter

    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "title"]

    queryset = Card.objects.all()

    def get_queryset(self):
        """
        Пользователь видит только свои карточки
        """
        return Card.objects.filter(
            owner=self.request.user
        ).select_related("owner")

    def perform_create(self, serializer):
        """
        Автоматически назначаем владельца
        """
        serializer.save(owner=self.request.user)

    def perform_update(self, serializer):
        """
        Обновление только своих карточек
        """
        serializer.save(owner=self.request.user)

    def perform_destroy(self, instance):
        """
        Защита от удаления чужих карточек (на всякий случай)
        """
        if instance.owner != self.request.user:
            raise PermissionDenied("You cannot delete this card")
        instance.delete()