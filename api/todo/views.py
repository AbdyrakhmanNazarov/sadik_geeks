from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .serializers import CardSerializer
from apps.todo.models import Card
from .pagination import CardPagination
from .filters import CardFilter
from .permissions import IsOwnerOrAdmin


class CardViewSet(ModelViewSet):
    serializer_class = CardSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    pagination_class = CardPagination
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = CardFilter
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "title"]

    def get_queryset(self):
        """
        Admin видит всё, user только свои карточки
        """
        user = self.request.user

        if user.is_staff:
            return Card.objects.all().select_related("owner")

        return Card.objects.filter(owner=user).select_related("owner")

    def perform_create(self, serializer):
        """
        Автоматически назначаем владельца
        """
        serializer.save(owner=self.request.user)