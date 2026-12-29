from django.shortcuts import render
from rest_framework import generics
from tracker.serializers import EmployeeSerializer, TaskSerializer, EmployeeInProgressTaskSerializer, ImportantTaskSerializer
from tracker.models import Employee, Task

# Create your views here.
class EmployeeCreateAPIView(generics.CreateAPIView):
    serializer_class = EmployeeSerializer
    queryset = Employee.objects.all()

class EmployeeListAPIView(generics.ListAPIView):
    serializer_class = EmployeeSerializer
    queryset = Employee.objects.all()

class EmployeeRetrieveAPIView(generics.RetrieveAPIView):
    serializer_class = EmployeeSerializer
    queryset = Employee.objects.all()

class EmployeeUpdateAPIView(generics.UpdateAPIView):
    serializer_class = EmployeeSerializer
    queryset = Employee.objects.all()

class EmployeeDestroyAPIView(generics.DestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

class TaskCreateAPIView(generics.CreateAPIView):
    serializer_class = TaskSerializer
    queryset = Task.objects.all()

class TaskListAPIView(generics.ListAPIView):
    serializer_class = TaskSerializer
    queryset = Task.objects.all()

class TaskRetrieveAPIView(generics.RetrieveAPIView):
    serializer_class = TaskSerializer
    queryset = Task.objects.all()

class TaskUpdateAPIView(generics.UpdateAPIView):
    serializer_class = TaskSerializer
    queryset = Task.objects.all()

class TaskDestroyAPIView(generics.DestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

def get_active_tasks_count(employee):
    return employee.tasks.filter(status = 'in_progress').count()

class BusyEmployeeListAPIView(generics.ListAPIView):
    """Класс, показывающий занятость сотрдуников"""
    serializer_class = EmployeeInProgressTaskSerializer

    def get_queryset(self):
        '''Только активные задачи'''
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



