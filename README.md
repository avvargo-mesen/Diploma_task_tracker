# Diploma Task Tracker
Это серверное приложение для управления задачами сотрудников, отслеживания дедлайнов и 
равномерного распределения нагрузки в команде.

## Стек технологий:
Python 3.14, 
Django, 
Django REST Framework, 
PostgreSQL, 
drf-yasg (Swagger / Redoc), 
Docker,
Docker Compose.

## Запуск через Docker:
- Cоздать файл .env на основе .env.sample и заполнить переменные окружения,
- Pапустить сборку и контейнеры командой 'docker-compose up --build',
- Открыть документацию Swagger по адресу http://127.0.0.1:8000/swagger/

## Описание основных эндпоинтов API:
1) '/employee/' и '/employee/<id>/' — CRUD для сотрудников;
2) '/task/' и '/task/<id>/' — CRUD для задач с валидацией сроков и родительских зависимостей;
3) '/employee/busy/' — список сотрудников, отсортированный по количеству активных задач;
4) '/task/important/' — список не взятых в работу задач, от которых зависят активные задачи.

## Тесты:
- coverage run --source='.' manage.py test 
- coverage report
```Name                                                            Stmts   Miss  Cover
-----------------------------------------------------------------------------------
- config\__init__.py                                                  0      0   100%
- config\asgi.py                                                      4      4     0%
- config\settings.py                                                 21      0   100%
- config\urls.py                                                      7      0   100%
- config\wsgi.py                                                      4      4     0%
- manage.py                                                          11      2    82%
- tracker\__init__.py                                                 0      0   100%
- tracker\admin.py                                                   12      0   100%
- tracker\apps.py                                                     3      0   100%
- tracker\management\__init__.py                                      0      0   100%
- tracker\management\commands\__init__.py                             0      0   100%
- tracker\management\commands\fill_db.py                             15     15     0%
- tracker\migrations\0001_initial.py                                  6      0   100%
- tracker\migrations\0002_remove_task_assignee_task_employee.py       5      0   100%
- tracker\migrations\__init__.py                                      0      0   100%
- tracker\models.py                                                  21      2    90%
- tracker\serializers.py                                             59      4    93%
- tracker\tests.py                                                   89      0   100%
- tracker\urls.py                                                     7      0   100%
- tracker\views.py                                                   26      0   100%
-----------------------------------------------------------------------------------
- TOTAL                                                             290     31    89% ```
