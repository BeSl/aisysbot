# Deployment Guide

## Production Deployment

This guide covers deploying the Telegram Bot Assistant to a production environment.

## Prerequisites

1. Docker and Docker Compose installed on the host system
2. At least 4GB RAM (8GB recommended for better LLM performance)
3. At least 20GB free disk space
4. Network access to pull Docker images
5. Telegram Bot Token from BotFather

## Deployment Steps

### 1. Prepare the Environment

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd telegram-bot-assistant
   ```

2. **Configure environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env to set your BOT_TOKEN and other sensitive settings
   ```

3. **Configure application settings:**
   ```bash
   # Edit config/app_settings.json to adjust settings for your environment
   ```

### 2. Configure Docker Compose

Review and adjust `docker-compose.yml` for your production environment:

- **Resource limits:** Adjust memory and CPU limits based on your hardware
- **Network configuration:** Ensure ports don't conflict with existing services
- **Volume paths:** Update volume paths if needed for your environment
- **Restart policies:** Production environments should use appropriate restart policies

### 3. Initialize Services

1. **Start the services:**
   ```bash
   docker-compose up -d
   ```

2. **Check service status:**
   ```bash
   docker-compose ps
   ```

3. **View logs to ensure services start correctly:**
   ```bash
   docker-compose logs -f
   ```

### 4. Initialize Ollama Models

1. **Enter the Ollama container:**
   ```bash
   docker exec -it bot-ollama sh
   ```

2. **Pull required models:**
   ```bash
   ollama pull llama3
   # Pull any additional models you plan to use
   ```

3. **Exit the container:**
   ```bash
   exit
   ```

### 5. Verify Deployment

1. **Check that all services are running:**
   ```bash
   docker-compose ps
   ```

2. **Verify database initialization:**
   ```bash
   docker-compose logs postgres
   ```

3. **Verify bot startup:**
   ```bash
   docker-compose logs bot
   ```

4. **Test the bot:**
   - Open Telegram
   - Find your bot
   - Send `/start` command

## Configuration for Production

### Environment Variables

Set these in your `.env` file:

```env
# Required - Your Telegram Bot Token
BOT_TOKEN=your_actual_bot_token_here

# Database password - change from default
DATABASE_PASSWORD=your_secure_password_here

# Ollama models to load
OLLAMA_MODELS=llama3
```

### Application Settings

Adjust `config/app_settings.json` for production:

```json
{
  "telegram": {
    "bot_token": "YOUR_BOT_TOKEN",
    "webhook_url": null,
    "polling_timeout": 30
  },
  "database": {
    "host": "postgres",
    "port": 5432,
    "name": "bot_assistant",
    "user": "bot_user",
    "password": "bot_password"
  },
  "llm": {
    "ollama_url": "http://ollama:11434",
    "default_model": "llama3",
    "tagging_model": "llama3",
    "summarization_model": "llama3",
    "timeout": 120
  },
  "web_extractor": {
    "timeout": 30,
    "max_content_length": 10485760,
    "user_agent": "TelegramBotAssistant/1.0"
  },
  "scheduler": {
    "check_interval": 60,
    "max_concurrent_notifications": 10
  },
  "logging": {
    "level": "INFO",
    "format": "standard",
    "file": "logs/bot.log"
  }
}
```

## Monitoring and Maintenance

### Log Monitoring

Monitor service logs regularly:

```bash
# View all logs
docker-compose logs -f

# View bot logs specifically
docker-compose logs -f bot

# View database logs
docker-compose logs -f postgres
```

### Database Backup

Regular database backups are essential:

```bash
# Create a backup
docker exec bot-postgres pg_dump -U bot_user bot_assistant > backup_$(date +%Y%m%d_%H%M%S).sql

# Restore from backup (be careful - this will overwrite existing data)
# docker exec -i bot-postgres psql -U bot_user bot_assistant < backup_file.sql
```

### Model Management

Manage Ollama models as needed:

```bash
# List models
curl http://localhost:11434/api/tags

# Pull new model
docker exec bot-ollama ollama pull model_name

# Remove unused model
docker exec bot-ollama ollama rm model_name
```

### Service Updates

To update the application:

1. **Pull the latest code:**
   ```bash
   git pull
   ```

2. **Rebuild and restart services:**
   ```bash
   docker-compose down
   docker-compose up --build -d
   ```

3. **Verify services are running:**
   ```bash
   docker-compose ps
   docker-compose logs -f
   ```

## Scaling Considerations

### Horizontal Scaling

For high-traffic bots, consider:

1. **Multiple bot instances:** Use webhook mode instead of polling
2. **Load balancing:** Distribute requests across instances
3. **Database connection pooling:** Optimize database connections
4. **Caching:** Implement Redis or similar for frequently accessed data

### Resource Allocation

Recommended minimum resources:
- **CPU:** 2 cores
- **RAM:** 4GB (8GB recommended)
- **Disk:** 20GB free space

For heavy usage:
- **CPU:** 4+ cores
- **RAM:** 8GB+
- **Disk:** 50GB+ free space

## Security Considerations

### Network Security

1. **Firewall:** Restrict access to only necessary ports
2. **TLS:** Use HTTPS for all external communications
3. **Network isolation:** Use Docker networks to isolate services

### Data Security

1. **Encryption:** Use encrypted connections between services
2. **Access control:** Restrict database access to application only
3. **Regular updates:** Keep all components updated with security patches

### Secrets Management

1. **Environment variables:** Store secrets in environment variables, not in code
2. **File permissions:** Restrict access to configuration files
3. **Rotation:** Regularly rotate passwords and tokens

## Troubleshooting

### Common Issues

1. **Bot not responding:**
   - Check bot logs: `docker-compose logs bot`
   - Verify BOT_TOKEN is correct
   - Ensure bot has network access

2. **Database connection errors:**
   - Check database logs: `docker-compose logs postgres`
   - Verify database credentials
   - Ensure database service is running

3. **LLM service issues:**
   - Check Ollama logs: `docker-compose logs ollama`
   - Verify models are loaded
   - Check resource usage

### Recovery Procedures

1. **Service restart:**
   ```bash
   docker-compose restart service_name
   ```

2. **Full restart:**
   ```bash
   docker-compose down
   docker-compose up -d
   ```

3. **Database recovery:**
   ```bash
   # From backup file
   docker exec -i bot-postgres psql -U bot_user bot_assistant < backup_file.sql
   ```

## Backup and Disaster Recovery

### Regular Backups

1. **Database:** Daily backups of PostgreSQL data
2. **Configuration:** Backup of config files and environment variables
3. **Models:** Backup of Ollama models if custom models are used

### Recovery Plan

1. **Restore database from backup**
2. **Reconfigure environment variables**
3. **Redeploy services**
4. **Reinstall Ollama models**
5. **Verify functionality**

This deployment guide provides a comprehensive approach to running the Telegram Bot Assistant in a production environment. Regular monitoring, maintenance, and updates are essential for continued reliable operation.