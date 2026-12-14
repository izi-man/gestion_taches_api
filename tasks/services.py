"""Opérations métier sur les tâches."""
from .models import Task
def list_tasks():
    return Task.objects.all().order_by("-created_at")
def get_task(task_id):
    return Task.objects.filter(pk=task_id).first()
def create_task(validated_data):
    return Task.objects.create(**validated_data)
def update_task(task, validated_data):
    for field, value in validated_data.items():
        setattr(task, field, value)
    task.save()
    return task
def delete_task(task):
    task.delete()
