# SPACE-150 PRO

## Запуск локально
1. Установите Python 3.10+.
2. `pip install -r requirements.txt`
3. `python app.py`
4. Откройте `http://127.0.0.1:5000`.

## Публикация на Render
- Создайте GitHub-репозиторий и загрузите все файлы и папки из архива.
- На Render выберите New + -> Web Service -> подключите репозиторий.
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
- Выберите Free и нажмите Deploy Web Service.

Игра сохраняет монеты, корабли и рекорды в localStorage браузера. Поэтому таблица рекордов локальная для каждого устройства/браузера, а не общая онлайн-таблица.
