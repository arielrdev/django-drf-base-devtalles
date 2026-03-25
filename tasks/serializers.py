#serializers ayuda interceptar datos de entrada para poder procesarlas.

from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:        
        model = Task
        fields = '__all__'
        read_only_fields = ["created_at"]

