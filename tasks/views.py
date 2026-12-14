from django.urls import reverse
from rest_framework import status, viewsets
from rest_framework.exceptions import NotFound
from rest_framework.response import Response
from .serializers import TaskSerializer
from . import services

class TaskViewSet(viewsets.ViewSet):
    def list(self, request):
        return Response(TaskSerializer(services.list_tasks(), many=True).data, status=status.HTTP_200_OK)

    def create(self, request):
        serializer = TaskSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task = services.create_task(serializer.validated_data)
        location = request.build_absolute_uri(reverse("task-detail", kwargs={"pk": task.pk}))
        return Response(TaskSerializer(task).data, status=status.HTTP_201_CREATED, headers={"Location": location})

    def retrieve(self, request, pk=None):
        task = services.get_task(pk)
        if task is None:
            raise NotFound("Tâche introuvable.")
        return Response(TaskSerializer(task).data, status=status.HTTP_200_OK)

    def update(self, request, pk=None):
        return self._update(request, pk, partial=False)

    def partial_update(self, request, pk=None):
        return self._update(request, pk, partial=True)

    def _update(self, request, pk, partial):
        task = services.get_task(pk)
        if task is None:
            raise NotFound("Tâche introuvable.")
        serializer = TaskSerializer(task, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        task = services.update_task(task, serializer.validated_data)
        return Response(TaskSerializer(task).data, status=status.HTTP_200_OK)

    def destroy(self, request, pk=None):
        task = services.get_task(pk)
        if task is None:
            raise NotFound("Tâche introuvable.")
        services.delete_task(task)
        return Response(status=status.HTTP_204_NO_CONTENT)
