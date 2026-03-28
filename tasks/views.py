from django.shortcuts import get_object_or_404
from .models import Task
from .serializers import TaskSerializer, RegisterSerializer
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from .permissions import IsOwner

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user).order_by("-created_at")

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
    
    def get_object(self):
        obj = get_object_or_404(self.get_queryset(), pk=self.kwargs.get("pk"))
        return obj
        

    @action(detail=False, methods=["get"])
    def completed(self, request):
        query_set = self.get_queryset().filter(completed=True)
        page = self.paginate_queryset(query_set)
        serializer = TaskSerializer(page, many=True)
        return self.get_paginated_response(serializer.data)
    
@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        return Response({
            "id": user.id,
            "username": user.username,
            "email": user.email,
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

