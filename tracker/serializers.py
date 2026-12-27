from rest_framework import serializers
from tracker.models import Employee, Task
from datetime import date

class EmployeeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Employee
        fields = ['id', 'full_name', 'position']



class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = ['id', 'title', 'parent_task', 'assignee', 'deadline', 'status']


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
        return attrs