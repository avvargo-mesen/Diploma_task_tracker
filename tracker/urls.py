from django.urls import path
from tracker.views import EmployeeCreateAPIView, EmployeeListAPIView, EmployeeRetrieveAPIView, EmployeeUpdateAPIView, EmployeeDestroyAPIView, TaskCreateAPIView, TaskListAPIView, TaskRetrieveAPIView, TaskUpdateAPIView, TaskDestroyAPIView

urlpatterns = [
    path("employee/create/", EmployeeCreateAPIView.as_view(), name='EmployeeCreate'),
    path("employee/", EmployeeListAPIView.as_view(), name='EmployeeList'),
    path("employee/<int:pk>/", EmployeeRetrieveAPIView.as_view(), name='EmployeeRetrieve'),
    path("employee/update/<int:pk>/", EmployeeUpdateAPIView.as_view(), name='EmployeeUpdate'),
    path("employee/delete/<int:pk>/", EmployeeDestroyAPIView.as_view(), name='EmployeeDelete'),
    path("task/create/", TaskCreateAPIView.as_view(), name='TaskCreate'),
    path("task/", TaskListAPIView.as_view(), name='TaskList'),
    path("task/<int:pk>/", TaskRetrieveAPIView.as_view(), name='TaskRetrieve'),
    path("task/update/<int:pk>/", TaskUpdateAPIView.as_view(), name='TaskUpdate'),
    path("task/delete/<int:pk>/", TaskDestroyAPIView.as_view(), name='TaskDelete'),
    ]