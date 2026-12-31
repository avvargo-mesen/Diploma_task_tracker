from rest_framework import serializers
from tracker.models import Employee, Task
from datetime import date


class EmployeeSerializer(serializers.ModelSerializer):
    """Сериализатор для создания, обновления и отображения данных сотрудника."""

    class Meta:
        model = Employee
        fields = ['id', 'full_name', 'position']


class TaskSerializer(serializers.ModelSerializer):
    """Сериализатор для задачи с валидацией дедлайна и родительской зависимости."""

    class Meta:
        model = Task
        fields = ['id', 'title', 'parent_task', 'employee', 'deadline', 'status']

    def validate_deadline(self, deadline):
        if deadline < date.today():
            raise serializers.ValidationError("Дата выполнения не может быть меньше сегодняшней даты")
        return deadline

    def validate(self, attrs):
        if attrs.get('parent_task') is not None:
            if attrs.get('deadline') > attrs.get('parent_task').deadline:
                raise serializers.ValidationError(
                    "Подзадача не может быть выполнена позже главной задачи")
            if self.instance is not None:
                if self.instance == attrs.get('parent_task'):
                    raise serializers.ValidationError("Задача не может быть связана сама с собой")
        return attrs  # словарь с проверенными базовыми полями, присланный пользователем в запросе


class EmployeeInProgressTaskSerializer(serializers.ModelSerializer):
    """Сериализатор для вывода сотрудника с количеством и списком его активных задач."""
    active_tasks_count = serializers.SerializerMethodField()
    """Число активных задач"""
    active_tasks = serializers.SerializerMethodField()
    """Список активных задач"""

    def get_active_tasks_count(self, obj):
        return obj.tasks.filter(status='in_progress').count()

    def get_active_tasks(self, obj):
        all_in_progress_tacks = obj.tasks.filter(status='in_progress')
        return TaskSerializer(all_in_progress_tacks, many=True).data

    class Meta:
        model = Employee
        fields = ['id', 'full_name', 'position', 'active_tasks_count', 'active_tasks']


class ImportantTaskSerializer(serializers.ModelSerializer):
    suitable_employees = serializers.SerializerMethodField()
    """Список подходящих сотрудников"""

    def get_suitable_employees(self, obj):
        employees = Employee.objects.all()
        if not employees:
            return []

        in_progress_tasks_list = []

        for employee in employees:
            count = employee.tasks.filter(status='in_progress').count()
            in_progress_tasks_list.append(count)
        min_tasks = min(in_progress_tasks_list)

        suitable_employees = []
        for employee in employees:
            count = employee.tasks.filter(status='in_progress').count()
            if count == min_tasks:
                suitable_employees.append(employee.full_name)
            elif Task.objects.filter(parent_task=obj, status='in_progress',
                                     employee=employee).exists() and count <= min_tasks + 2:
                suitable_employees.append(employee.full_name)
        return suitable_employees

    class Meta:
        model = Task
        fields = ['id', 'title', 'deadline', 'suitable_employees']
