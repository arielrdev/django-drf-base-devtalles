from rest_framework.views import APIView
from .models import Task
from .serializers import TaskSerializer
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.pagination import PageNumberPagination
from django.conf import settings

#Ruta 1
class TaskListCreateAPIView(APIView):

    def get(self, request):
        query_set = Task.objects.all().order_by("-created_at")
        # Aceptar query params para filtrar /tasks?completed=true
        completed = request.query_params.get("completed")
        if completed in ("true", "false"):
            query_set = query_set.filter(completed=(completed=="true"))
        
        #Páginador
        paginator = PageNumberPagination()
        paginator.page_size = settings.REST_FRAMEWORK["PAGE_SIZE"]
        page = paginator.paginate_queryset(query_set, request)

        serializer = TaskSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)
    

    def post(self, request):
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save() #En este punto se guarda en la bd
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# Ruta 2
class TaskRetrieveUpdateDeleteAPIView(APIView):
    """ GET, PUT, PATCH, DELETE """

    def get_object(self, pk):
        return get_object_or_404(Task, pk=pk)
    
    def get(self, request, pk):
        task = self.get_object(pk)
        serializer = TaskSerializer(task)
        return Response(serializer.data)
    
    def put(self, request, pk):
        task = self.get_object(pk)
        serializer = TaskSerializer(task, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, pk):
            task = self.get_object(pk)
            serializer = TaskSerializer(task, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        task = self.get_object(pk)
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)