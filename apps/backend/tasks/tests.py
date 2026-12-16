from rest_framework.test import APITestCase

from .models import Task


class TaskApiTests(APITestCase):
    def test_create_move_and_list(self):
        url = "/api/v1/tasks/"
        response = self.client.post(url, {"title": "  Validar API  ", "stage": "done"}, format="json")
        self.assertEqual(response.status_code, 201)
        task_id = response.data["id"]
        self.assertEqual(response.data["stage"], "todo")
        response = self.client.patch(f"{url}{task_id}/", {"stage": "done"}, format="json")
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
