from rest_framework.test import APITestCase
from django.urls import reverse
from tracker.models import Employee, Task
from rest_framework import status


# Create your tests here.
class EmployeeTestCase(APITestCase):
    """Тестовый класс сотрдуники"""

    def setUp(self):
        self.employee = Employee.objects.create(full_name='Сидоров Иван Петрович', position='менеджер')

    def test_employee_create(self):
        """создание тестового сотрудника"""
        url = reverse('EmployeeCreate')
        data = {'full_name': 'Сидоров Иван Петрович', 'position': 'менеджер'}

        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Employee.objects.count(), 2)

    def test_employee__list(self):
        """вывод тестового списка сотрдуничков"""
        url = reverse('EmployeeList')

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_employee_retrieve(self):
        """вывод тестового сотрудника"""
        url = reverse('EmployeeRetrieve', args=[self.employee.id])

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Employee.objects.count(), 1)

    def test_employeeUpdate(self):
        """обновление тестового сотрудника"""
        url = reverse('EmployeeUpdate', args=[self.employee.id])
        data = {'full_name': 'Сидоров Иван Петрович', 'position': 'старший менеджер'}

        response = self.client.patch(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['position'], 'старший менеджер')

    def test_employeeDestroy(self):
        """удаление тестового сотрудника"""
        url = reverse('EmployeeDelete', args=[self.employee.id])

        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Employee.objects.count(), 0)


class TaskTestCase(APITestCase):
    """Тестовый класс задача"""

    def setUp(self):
        self.employee = Employee.objects.create(full_name='Сидоров Иван Петрович', position='менеджер')
        self.second_employee = Employee.objects.create(full_name='Орлов Олег Петрович', position='старший менеджер')
        self.task = Task.objects.create(title='Отчет', employee=self.employee, deadline='2027-01-30', status='new')

    def test_task_create(self):
        """создание тестовой задачи"""
        url = reverse('TaskCreate')
        data = {'title': 'Отчет', 'employee': self.employee.id, 'deadline': '2027-01-30', 'status': 'new'}

        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 2)

    def test_task_list(self):
        """вывод списка тестовых задач"""
        url = reverse('TaskList')

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_task_retrieve(self):
        """вывод тестовой задачи"""
        url = reverse('TaskRetrieve', args=[self.task.id])

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Task.objects.count(), 1)

    def test_task_update(self):
        """обновление тестовой задачи"""
        url = reverse('TaskUpdate', args=[self.task.id])
        data = {'title': 'Собрание', 'employee': self.employee.id, 'deadline': '2027-01-30', 'status': 'new'}

        response = self.client.patch(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Собрание')

    def test_task_delete(self):
        """удаление тестовой задачи"""
        url = reverse('TaskDelete', args=[self.task.id])

        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Task.objects.count(), 0)

    def test_task_deadline_in_past(self):
        """проверка неверной даты окончания задачи"""
        url = reverse('TaskCreate')
        data = {'title': 'Отчет', 'employee': self.employee.id, 'deadline': '2026-12-12', 'status': 'new'}

        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_subtask_deadline_later_than_parent(self):
        """проверка даты окончания подзадачи позже родительской"""
        url = reverse('TaskCreate')
        data = {'title': 'Отчет', 'employee': self.employee.id, 'parent_task': self.task.id, 'deadline': '2027-02-02',
                'status': 'new'}

        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_busy_employees(self):
        """проверка на занятость сотрудников"""
        url = reverse('BusyEmployee')
        Task.objects.create(title='Сбор данных', employee=self.second_employee, deadline='2027-01-30',
                            status='in_progress')

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]['id'], self.second_employee.id)

    def test_important_tasks(self):
        """проверка на важность задачи"""
        url = reverse('ImportantTaskList')
        Task.objects.create(title='Сбор данных', parent_task=self.task, employee=self.second_employee,
                            deadline='2027-01-30',
                            status='in_progress')

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
