# AI QA Spring Project

Проект содержит Spring Boot приложение для тестирования AI и вспомогательный Python-скрипт для проверки ответов.

## Содержание

- `src/` — исходники Spring Boot приложения
- `pom.xml` — конфигурация Maven
- `HELP.md` — текущая документация по проекту
- `python-tests/test_ai_java.py` — Python-тест для проверки ответа приложения

## Быстрый старт

1. Запустите Spring Boot приложение:
   - Windows: `mvnw.cmd spring-boot:run`
   - PowerShell: `./mvnw spring-boot:run`

2. Для Python-теста установите зависимости:
   - `python -m pip install requests deepeval`

3. Запустите тест:
   - `python python-tests/test_ai_java.py`

## Важные примечания

- Тест ожидает, что приложение доступно по адресу `http://localhost:8080/api/ai/ask`
- В файле `python-tests/test_ai_java.py` перед запуском замените `API_KEY` на ваш рабочий ключ, если это требуется.
- Этот документ сохранён в кодировке UTF-8.

## Структура ветки

- `ai-testing` — основная ветка для тестирования AI
- `python-tests/` — папка с дополнительными тестами
