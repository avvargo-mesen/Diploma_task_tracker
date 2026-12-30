from django.contrib import admin
from .models import Employee, Task


# Register your models here.
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    """Конфигурация отображения модели Employee в админ-панели."""
    list_display = ('full_name', 'position',)
    list_filter = ('position',)
    search_fields = ('full_name',)


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Конфигурация отображения модели Task в админ-панели."""
    list_display = ('title', 'employee', 'parent_task', 'deadline', 'status',)
    list_filter = ('employee', 'deadline', 'status',)
    search_fields = ('title',)
