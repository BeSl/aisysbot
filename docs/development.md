# Development Guide

## Project Structure

```
telegram-bot-assistant/
│
├── src/                          # Main source code
│   ├── bot/                      # Telegram bot core
│   │   ├── handlers/             # Message handlers for different functionalities
│   │   ├── commands/             # Command processors
│   │   └── filters/              # Custom filters for message processing
│   │
│   ├── database/                 # Database layer
│   │   ├── models/               # Database models
│   │   └── repositories/         # Data access objects
│   │
│   ├── services/                 # Business logic services
│   │   ├── llm/                  # LLM integration services
│   │   ├── web_extractor/        # Web content extraction services
│   │   └── reminder/             # Reminder management services
│   │
│   ├── models/                   # Application data models
│   ├── utils/                    # Utility functions
│   └── config/                   # Configuration loading
│
├── tests/                        # Test suite
│   ├── unit/                     # Unit tests
│   └── integration/              # Integration tests
│
├── config/                       # Configuration files
├── docs/                         # Documentation
├── docker/                       # Docker-related files
│   ├── postgres/                 # PostgreSQL initialization scripts
│   └── ollama/                   # Ollama model configurations
│
├── scripts/                      # Utility scripts
├── .github/                      # GitHub Actions workflows
│   └── workflows/               # CI/CD pipeline definitions
├── Dockerfile                    # Main Dockerfile
├── docker-compose.yml            # Docker Compose configuration
├── requirements.txt              # Python dependencies
└── README.md                     # Project documentation
```

## Setting Up Development Environment

### Prerequisites

1. Python 3.11+
2. Docker and Docker Compose
3. Git

### Local Development Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd telegram-bot-assistant
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env to add your BOT_TOKEN
   ```

5. **Start development services:**
   ```bash
   docker-compose up -d postgres ollama
   ```

6. **Initialize the database:**
   ```bash
   # Run the initialization script
   docker exec -it bot-postgres psql -U bot_user -d bot_assistant -f /docker-entrypoint-initdb.d/init.sql
   ```

7. **Run the bot:**
   ```bash
   python src/main.py
   ```

## Continuous Integration

This project uses GitHub Actions for continuous integration. The workflows are defined in `.github/workflows/`:

- `ci-cd.yml` - Main CI/CD pipeline including testing, building, and deployment
- `code-quality.yml` - Code quality checks including linting and formatting
- `dependency-updates.yml` - Automated dependency updates

See [CI/CD documentation](ci-cd.md) for more details on how to configure and customize the workflows.

## Database Development

### Database Models

All database models are located in `src/database/models/`. Each model represents a table in the PostgreSQL database.

**Key principles:**
- Models should only contain data attributes and basic methods
- Business logic should be in services, not models
- All datetime fields should be timezone-aware

### Repositories

Repositories in `src/database/repositories/` handle all database operations.

**Key principles:**
- Each repository corresponds to one model
- Repositories should handle database connections and queries
- Repositories should not contain business logic
- All database errors should be caught and re-raised as custom exceptions

### Database Migrations

To add new fields or tables:
1. Update the model in `src/database/models/`
2. Modify the initialization script in `docker/postgres/init.sql`
3. Update the repository methods if needed
4. Create new repository methods for new functionality

## Service Development

### Adding New Services

1. Create a new directory in `src/services/`
2. Implement the service class with clear methods
3. Add custom exceptions in `src/services/exceptions.py` if needed
4. Write unit tests in `tests/unit/services/`

## Bot Development

### Commands

Commands in `src/bot/commands/` handle specific Telegram bot commands.

**Key principles:**
- Each command should have a single responsibility
- Commands should delegate to services for business logic
- Commands should handle Telegram-specific concerns (formatting responses, etc.)
- Commands should be asynchronous

### Handlers

Handlers in `src/bot/handlers/` process different types of messages.

**Key principles:**
- Handlers should be focused on specific message types
- Handlers should delegate to services for business logic
- Handlers should be testable with mock messages
- Handlers should be asynchronous

### Filters

Filters in `src/bot/filters/` determine which messages should be processed.

**Key principles:**
- Filters should be simple and fast
- Filters should not have side effects
- Filters should be reusable across handlers

## Testing

### Unit Tests

Unit tests are located in `tests/unit/` and should test individual components in isolation.

**Running unit tests:**
```bash
pytest tests/unit/
```

### Integration Tests

Integration tests are located in `tests/integration/` and test interactions between components.

**Running integration tests:**
```bash
pytest tests/integration/
```

### Writing Tests

**Best practices:**
- Use descriptive test method names
- Test one behavior per test method
- Use mocks to isolate the component under test
- Test both success and error cases
- Use fixtures for common setup

## Configuration

### Application Settings

Application settings are loaded from `config/app_settings.json` and can be overridden by environment variables.

**Adding new settings:**
1. Add the setting to `config/app_settings.json`
2. Update the ConfigLoader if special handling is needed
3. Use the setting in your code with `config_loader.get_setting('path.to.setting', default_value)`

### Environment Variables

Environment variables in `.env` override configuration file settings for sensitive data.

**Adding new environment variables:**
1. Add the variable to `.env.example`
2. Use it in `docker-compose.yml` if needed
3. Access it in code with `os.getenv('VARIABLE_NAME', default_value)`

## Docker Development

### Building Images

To rebuild the bot image:
```bash
docker-compose build bot
```

### Running Services

To run specific services:
```bash
docker-compose up -d service_name
```

### Viewing Logs

To view service logs:
```bash
docker-compose logs -f service_name
```

## Code Quality

### Linting

The project uses flake8 for linting.

**Running linting:**
```bash
flake8 .
```

### Formatting

The project uses black for code formatting and isort for import sorting.

**Running auto-formatting:**
```bash
black .
isort .
```

## Contributing

### Branching Strategy

- `main`: Production-ready code
- `develop`: Development branch
- `feature/*`: Feature branches
- `hotfix/*`: Hotfix branches

### Pull Request Process

1. Create a feature branch from `develop`
2. Implement your changes
3. Write tests for new functionality
4. Update documentation if needed
5. Submit a pull request to `develop`
6. Request code review
7. Address feedback
8. Merge after approval

### Code Review Guidelines

- Check for adherence to project architecture
- Verify error handling
- Ensure proper test coverage
- Check for security issues
- Review code clarity and documentation