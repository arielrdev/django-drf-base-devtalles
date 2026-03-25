from rest_framework.views import APIView
from .models import Task
from .serializers import TaskSerializer
from rest_framework.response import Response
from rest_framework import status


class TaskListCreateAPIView(APIView):

    def get(self, request):
        query_set = Task.objects.all().order_by("created_at")
        serializer = TaskSerializer(query_set, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save() #En este punto se guarda en la bd
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)