from rest_framework import generics, serializers
from rest_framework.permissions import AllowAny

from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ("id", "title", "stage")
        read_only_fields = ("id", "stage")


class TaskStageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ("stage",)


class TaskList(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [AllowAny]


class TaskDetail(generics.UpdateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskStageSerializer
    permission_classes = [AllowAny]
    http_method_names = ["patch", "options"]
