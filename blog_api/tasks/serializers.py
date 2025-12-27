from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.email')

    class Meta:
        model = Task
        fields = ('id', 'title', 'description', 'is_completed', 'owner', 'created_at')
        read_only_fields = ('id', 'owner', 'created_at')
