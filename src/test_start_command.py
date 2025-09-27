"""
Тестовый скрипт для проверки команды /start.
"""

import os
import sys
import logging
from unittest.mock import Mock

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

# Set environment variables for database connection (these match the docker-compose setup)
os.environ['DATABASE_HOST'] = 'postgres'
os.environ['DATABASE_PORT'] = '5432'
os.environ['DATABASE_NAME'] = 'bot_assistant'
os.environ['DATABASE_USER'] = 'bot_user'
os.environ['DATABASE_PASSWORD'] = 'bot_password'

from src.bot.commands.start_command import handle_start_command

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def test_start_command():
    """Тестирование команды /start."""
    try:
        logger.info("Тестирование команды /start")
        
        # Создание мock объекта сообщения
        mock_message = Mock()
        mock_message.from_user.id = 123456789
        mock_message.from_user.username = "testuser"
        mock_message.from_user.first_name = "Test"
        mock_message.from_user.last_name = "User"
        
        # Вызов команды /start
        response = await handle_start_command(mock_message)
        logger.info(f"Ответ команды /start: {response}")
        logger.info("Команда /start успешно выполнена")
        
    except Exception as e:
        logger.error(f"Ошибка при тестировании команды /start: {str(e)}")
        import traceback
        logger.error(f"Traceback: {traceback.format_exc()}")
        raise

if __name__ == "__main__":
    import asyncio
    asyncio.run(test_start_command())