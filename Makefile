# Makefile for Telegram Bot Assistant

# Default target
.PHONY: help
help:
	@echo "Telegram Bot Assistant Makefile"
	@echo "Available targets:"
	@echo "  run              - Start the bot locally"
	@echo "  test             - Run all tests"
	@echo "  test-unit        - Run unit tests"
	@echo "  test-integration - Run integration tests"
	@echo "  lint             - Run code linting"
	@echo "  format           - Format code with black and isort"
	@echo "  ci               - Run local CI checks (tests + linting)"
	@echo "  build            - Build Docker images"
	@echo "  up               - Start all services with Docker Compose"
	@echo "  down             - Stop all services"
	@echo "  logs             - View service logs"
	@echo "  clean            - Remove generated files and stop services"

# Run the bot locally
.PHONY: run
run:
	python src/main.py

# Run all tests
.PHONY: test
test:
	pytest tests/ -v

# Run unit tests
.PHONY: test-unit
test-unit:
	pytest tests/unit/ -v

# Run integration tests
.PHONY: test-integration
test-integration:
	pytest tests/integration/ -v

# Run code linting
.PHONY: lint
lint:
	flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
	flake8 . --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics

# Format code
.PHONY: format
format:
	black .
	isort .

# Run local CI checks
.PHONY: ci
ci: test lint
	@echo "All CI checks passed!"

# Build Docker images
.PHONY: build
build:
	docker-compose build

# Start all services
.PHONY: up
up:
	docker-compose up -d

# Stop all services
.PHONY: down
down:
	docker-compose down

# View service logs
.PHONY: logs
logs:
	docker-compose logs -f

# Clean up
.PHONY: clean
clean: down
	@echo "Services stopped"