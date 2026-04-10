from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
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
    queryset = Card.objects.none() 

    def get_queryset(self):
        return Card.objects.filter(owner=self.request.user).select_related("owner")

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)