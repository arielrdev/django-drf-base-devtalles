from .models import Task
from .serializers import TaskSerializer
from rest_framework import viewsets
from rest_framework.decorators import action

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all().order_by("-created_at")
    serializer_class = TaskSerializer
    
    @action(detail=False, methods=["get"])
    def completed(self, request):
        query_set = self.get_queryset().filter(completed=True)
        page = self.paginate_queryset(query_set)
        serializer = TaskSerializer(page, many=True)
        return self.get_paginated_response(serializer.data)
    
