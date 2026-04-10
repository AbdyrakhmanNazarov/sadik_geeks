from rest_framework import serializers
from apps.todo.models import Card


class CardSerializer(serializers.ModelSerializer):
    owner = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Card
        fields = (
            'id',
            'owner',
            'title',
            'description',
            'is_completed',
            'created_at',
        )
        read_only_fields = ('id', 'owner', 'created_at')