from uuid import uuid4

from django.conf import settings
from django.core.cache import cache
from django.db import transaction
from rest_framework import generics, serializers
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .models import Task
from .tasks import record_task_completion

TASK_LIST_VERSION = "tasks:list:version"
TASK_LIST_TTL = 60


def invalidate_task_list():
    # Capture a new version only after the write is visible to other requests.
    transaction.on_commit(lambda: cache.set(TASK_LIST_VERSION, uuid4().hex, timeout=None))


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

    def list(self, request, *args, **kwargs):
        version = cache.get_or_set(TASK_LIST_VERSION, lambda: uuid4().hex, timeout=None)
        # An in-flight reader can only refill its own version after invalidation.
        key = f"tasks:list:{version}"
        data = cache.get_or_set(
            key,
            lambda: list(self.get_serializer(self.get_queryset(), many=True).data),
            timeout=TASK_LIST_TTL,
        )
        return Response(data)

    def perform_create(self, serializer):
        super().perform_create(serializer)
        invalidate_task_list()


class TaskDetail(generics.UpdateAPIView):
    queryset = Task.objects.select_for_update()
    serializer_class = TaskStageSerializer
    permission_classes = [AllowAny]
    http_method_names = ["patch", "options"]

    @transaction.atomic
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    def perform_update(self, serializer):
        previous_stage = serializer.instance.stage
        super().perform_update(serializer)
        invalidate_task_list()
        task = serializer.instance
        if settings.CELERY_BROKER_URL and previous_stage != Task.Stage.DONE and task.stage == Task.Stage.DONE:
            task_id = str(task.pk)
            transaction.on_commit(lambda: record_task_completion.delay(task_id), robust=True)
