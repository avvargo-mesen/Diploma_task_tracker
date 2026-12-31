from rest_framework import generics, viewsets

from tracker.serializers import EmployeeSerializer, TaskSerializer, EmployeeInProgressTaskSerializer, \
    ImportantTaskSerializer
from tracker.models import Employee, Task


# Create your views here.
class EmployeeViewSet(viewsets.ModelViewSet):
    """Вьюсет для CRUD-операций с сотрудниками."""
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


class TaskViewSet(viewsets.ModelViewSet):
    """Вьюсет для CRUD-операций с задачами."""
    queryset = Task.objects.all()
    serializer_class = TaskSerializer


def get_active_tasks_count(employee):
    return employee.tasks.filter(status='in_progress').count()


class BusyEmployeeListAPIView(generics.ListAPIView):
    """Класс, показывающий занятость сотрдуников"""
    serializer_class = EmployeeInProgressTaskSerializer

    def get_queryset(self):
        '''Сотрудники отфильтрованные только по активным задачам'''
        employees = Employee.objects.all()
        employees = sorted(employees, key=get_active_tasks_count, reverse=True)
        return employees


class ImportantTaskListAPIView(generics.ListAPIView):
    """Класс, показывающий распределение важных задач"""
    serializer_class = ImportantTaskSerializer

    def get_queryset(self):
        new_tasks = Task.objects.filter(status='new')
        important_tasks = []
        for task in new_tasks:
            if Task.objects.filter(parent_task=task, status='in_progress').exists():
                important_tasks.append(task)
        return important_tasks
