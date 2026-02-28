# Funding Aggregator — Grant & Scholarship Aggregator

Проект: агрегатор грантов, стипендий и конкурсов финансирования (аналог GrantForward)

Цель: предоставить пользователям удобный поиск, фильтрацию и подписку на релевантные возможности финансирования.

Технологии (предложение):
- Backend: FastAPI
- DB: PostgreSQL
- Frontend: React (Vite) + Tailwind
- Containerization: Docker + docker-compose
- CI/CD: GitHub Actions

Быстрый запуск локально (backend):

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Дальше: реализовать аутентификацию, модели базы данных, CRUD для грантов, фронтенд и деплой.
