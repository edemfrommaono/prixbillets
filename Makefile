.PHONY: dev build up down migrate seed test lint clean

# Default: Start development environment
dev:
	docker-compose up --build

# Build all images
build:
	docker-compose build

# Start services in detached mode
up:
	docker-compose up -d

# Stop all services
down:
	docker-compose down

# Run Database Migrations (via API container)
migrate:
	docker-compose run --rm api alembic upgrade head

# Seed Database
seed:
	docker-compose run --rm api python scripts/seed.py

# Run Tests
test:
	@echo "Running Backend Tests..."
	docker-compose run --rm api pytest
	@echo "Running Frontend Tests..."
	docker-compose run --rm web npm test

# Lint Code
lint:
	@echo "Linting Backend..."
	docker-compose run --rm api flake8 .
	@echo "Linting Frontend..."
	docker-compose run --rm web npm run lint

# Clean up artifacts
clean:
	docker-compose down -v
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
