from django.contrib import admin
from .models import Employee, Task

# Register your models here.
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'position',)
    list_filter = ('position',)
    search_fields = ('full_name',)

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'assignee', 'parent_task', 'deadline', 'status',)
    list_filter = ('assignee', 'deadline', 'status',)
    search_fields = ('title', )