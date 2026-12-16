from unittest.mock import patch

from django.conf import settings
from django.core.cache import cache
from rest_framework.test import APITestCase

from .models import Task
from .views import TASK_LIST_VERSION


class TaskApiTests(APITestCase):
    def setUp(self):
        configuration = {**settings.CACHES["default"], "KEY_PREFIX": "cloudtask-test"}
        self.enterContext(self.settings(CACHES={"default": configuration}))
        cache.delete(TASK_LIST_VERSION)
        self.addCleanup(cache.delete, TASK_LIST_VERSION)

    @patch("tasks.views.record_task_completion.delay")
    def test_create_move_and_list(self, enqueue):
        url = "/api/v1/tasks/"
        self.assertEqual(self.client.get(url).data, [])
        if settings.REDIS_URL:
            with self.assertNumQueries(0):
                self.assertEqual(self.client.get(url).data, [])
        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(url, {"title": "  Validar API  ", "stage": "done"}, format="json")
        self.assertEqual(response.status_code, 201)
        task_id = response.data["id"]
        self.assertEqual(response.data["stage"], "todo")
        expected = {"id": task_id, "title": "Validar API", "stage": "todo"}
        self.assertEqual(self.client.get(url).data, [expected])
        if settings.REDIS_URL:
            with self.assertNumQueries(0):
                self.assertEqual(self.client.get(url).data, [expected])
        with self.settings(CELERY_BROKER_URL="redis://unused/1"):
            with self.captureOnCommitCallbacks(execute=True):
                response = self.client.patch(f"{url}{task_id}/", {"stage": "doing"}, format="json")
            self.assertEqual(response.status_code, 200)
            enqueue.assert_not_called()
            with self.captureOnCommitCallbacks(execute=True):
                response = self.client.patch(f"{url}{task_id}/", {"stage": "done"}, format="json")
                enqueue.assert_not_called()
            enqueue.assert_called_once_with(task_id)
            with self.captureOnCommitCallbacks(execute=True):
                repeated = self.client.patch(f"{url}{task_id}/", {"stage": "done"}, format="json")
            self.assertEqual(repeated.status_code, 200)
            enqueue.assert_called_once_with(task_id)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Task.objects.get(pk=task_id).stage, "done")
        self.assertEqual(self.client.get(url).data, [{"id": task_id, "title": "Validar API", "stage": "done"}])

    def test_invalid_payload(self):
        url = "/api/v1/tasks/"
        self.assertEqual(self.client.post(url, {"title": "  "}, format="json").status_code, 400)
        task = Task.objects.create(title="Tarefa")
        response = self.client.patch(f"{url}{task.pk}/", {"stage": "invalid"}, format="json")
        self.assertEqual(response.status_code, 400)
        task.refresh_from_db()
        self.assertEqual(task.stage, "todo")
