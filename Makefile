.PHONY: up down test migrate lint format

up:
	cp -n .env.example .env 2>/dev/null || true
	docker-compose up --build -d

down:
	docker-compose down -v

test:
	docker-compose exec auth-service pytest -v --cov=app --cov-report=term-missing
	docker-compose exec dashboard-service pytest -v --cov=app --cov-report=term-missing

migrate:
	docker-compose exec auth-service alembic upgrade head
	docker-compose exec dashboard-service alembic upgrade head

lint:
	docker-compose exec auth-service ruff check .
	docker-compose exec dashboard-service ruff check .

format:
	docker-compose exec auth-service ruff format .
	docker-compose exec dashboard-service ruff format .
