# Тестовое задание: Видео сервис
## 🚀 Запуск проекта
- В корне проекта создать `.env` :
```text
PG_HOST=db
PG_PORT=5432
PG_DB=videos_db
PG_USER=postgres
PG_PASSWORD=postgres

APP_NAME=Video Service
APP_HOST=0.0.0.0
APP_PORT=8000
```

- Запустить Docker
```bash

docker compose up
```
- После запуска:
` API: http://localhost:8000`
` Swagger UI: http://localhost:8000/docs`
