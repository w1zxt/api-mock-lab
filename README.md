# api-mock-lab

Local configurable JSON HTTP mock server.

## Run
Python 3.11+. Install dependencies: `pip install -r requirements.txt`.

```bash
python app.py examples/routes.json
```

Tests: `pip install pytest && python -m pytest -q`.

## Русский
Локальный мок-сервер HTTP API. Установка и запуск — команды выше. Демонстрационный проект с открытым кодом.

## Limitations / Ограничения
Loopback only; static responses, no request-body processing or auth. / Только локальные статические ответы.

[Portfolio](https://w1zxt.github.io/)
