from django.core.management.base import BaseCommand
from tracker.models import Employee, Task
from datetime import date, timedelta


class Command(BaseCommand):
    help = 'Заполнение базы тестовыми данными'

    def handle(self, *args, **options):
        emp1, _ = Employee.objects.get_or_create(full_name='Смирнов Алексей Викторович', position='ведущий разработчик')
        emp2, _ = Employee.objects.get_or_create(full_name='Козлова Елена Сергеевна', position='аналитик')
        emp3, _ = Employee.objects.get_or_create(full_name='Морозов Дмитрий Андреевич', position='тестировщик')

        task1, _ = Task.objects.get_or_create(title='Запуск новой версии API',
                                              deadline=date.today() + timedelta(days=14), status='new')
        task2, _ = Task.objects.get_or_create(title='Написание ТЗ на интеграцию', parent_task=task1, employee=emp2,
                                              deadline=date.today() + timedelta(days=7), status='in_progress')
        task3, _ = Task.objects.get_or_create(title='Оптимизация запросов БД', employee=emp1,
                                              deadline=date.today() + timedelta(days=5), status='in_progress')
        task4, _ = Task.objects.get_or_create(title='Настройка логирования', employee=emp1,
                                              deadline=date.today() + timedelta(days=8), status='in_progress')
        task5, _ = Task.objects.get_or_create(title='Ревью кода модуля отчетов', employee=emp1,
                                              deadline=date.today() + timedelta(days=10), status='in_progress')

        self.stdout.write('База успешно заполнена тестовыми данными')
