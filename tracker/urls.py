from django.urls import path, include
from rest_framework.routers import DefaultRouter
from tracker.views import EmployeeViewSet, TaskViewSet, BusyEmployeeListAPIView, ImportantTaskListAPIView


router = DefaultRouter()
router.register(r'employee', EmployeeViewSet, basename='employee')
router.register(r'task', TaskViewSet, basename='task')

urlpatterns = [
    path("employee/busy/", BusyEmployeeListAPIView.as_view(), name='BusyEmployee'),
    path("task/important/", ImportantTaskListAPIView.as_view(), name='ImportantTaskList'),
    path('', include(router.urls))
]
