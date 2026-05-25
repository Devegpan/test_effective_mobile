# Effective Mobile - Docker Deployment
## Описание
Простое веб-приложение с Python backend и Nginx reverse proxy.
## Технологии
- Python 3.11 (http.server)
- Nginx 1.30.1
- Docker + Docker Compose
## Структура
- `backend/` — Python HTTP-сервер
- `nginx/` — Nginx конфигурация
- `docker-compose.yml` — оркестрация
## Запуск
```bash
docker compose up -d --build
Проверка
curl http://localhost
# => Hello from Effective Mobile!
Архитектура
Пользователь → Nginx:80 → Backend:8080 → Python app
Остановка
docker compose down
Логи
docker compose logs -f
