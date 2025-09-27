# Makefile for Telegram Bot Assistant

# Variables
PYTHON := python3
PIP := pip
DOCKER := docker
DOCKER_COMPOSE := docker-compose

# Default target
.PHONY: help
help:
	@echo "Telegram Bot Assistant - Makefile"
	@echo ""
	@echo "Usage:"
	@echo "  make install-deps     Install Python dependencies"
	@echo "  make init-db          Initialize database"
	@echo "  make start            Start all services"
	@echo "  make start-bot        Start only the bot service"
	@echo "  make stop             Stop all services"
	@echo "  make test             Run tests"
	@echo "  make health           Run health checks"
	@echo "  make logs             View service logs"
	@echo "  make build            Build Docker images"
	@echo "  make clean            Stop and remove containers"
	@echo "  make clean-volumes    Remove volumes (WARNING: deletes data)"
	@echo "  make pull-models      Pull default Ollama models"
	@echo "  make backup-db        Create database backup"
	@echo "  help                  Show this help message"

# Install Python dependencies
.PHONY: install-deps
install-deps:
	$(PIP) install -r requirements.txt

# Initialize database
.PHONY: init-db
init-db:
	$(PYTHON) scripts/init_db.py

# Start all services
.PHONY: start
start:
	$(DOCKER_COMPOSE) up -d

# Start only the bot service
.PHONY: start-bot
start-bot:
	$(DOCKER_COMPOSE) up -d bot

# Stop all services
.PHONY: stop
stop:
	$(DOCKER_COMPOSE) down

# Run tests
.PHONY: test
test:
	$(PYTHON) scripts/run_tests.py

# Run health checks
.PHONY: health
health:
	$(PYTHON) scripts/health_check.py

# View service logs
.PHONY: logs
logs:
	$(DOCKER_COMPOSE) logs -f

# Build Docker images
.PHONY: build
build:
	$(DOCKER_COMPOSE) build

# Clean up containers
.PHONY: clean
clean:
	$(DOCKER_COMPOSE) down

# Clean up volumes (WARNING: deletes data)
.PHONY: clean-volumes
clean-volumes:
	$(DOCKER_COMPOSE) down -v

# Pull default Ollama models
.PHONY: pull-models
pull-models:
	$(DOCKER_COMPOSE) exec ollama ollama pull llama3

# Create database backup
.PHONY: backup-db
backup-db:
	$(DOCKER_COMPOSE) exec postgres pg_dump -U bot_user bot_assistant > backup_$$(date +%Y%m%d_%H%M%S).sql