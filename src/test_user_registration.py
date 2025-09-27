"""
Тестовый скрипт для проверки регистрации пользователей.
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

async def test_new_user_registration():
    """Тестирование регистрации нового пользователя."""
    try:
        logger.info("Тестирование регистрации нового пользователя")
        
        # Создание mock объекта сообщения для нового пользователя
        mock_message = Mock()
        mock_message.from_user.id = 999999999  # Уникальный ID для нового пользователя
        mock_message.from_user.username = "newuser"
        mock_message.from_user.first_name = "New"
        mock_message.from_user.last_name = "User"
        
        # Вызов команды /start
        response = await handle_start_command(mock_message)
        logger.info(f"Ответ команды /start для нового пользователя: {response}")
        
        # Проверка, что пользователь был зарегистрирован как новый
        if "Добро пожаловать! Вы успешно зарегистрированы в системе" in response:
            logger.info("✅ Новый пользователь успешно зарегистрирован")
            return True
        else:
            logger.error("❌ Новый пользователь не был зарегистрирован корректно")
            return False
        
    except Exception as e:
        logger.error(f"Ошибка при тестировании регистрации нового пользователя: {str(e)}")
        import traceback
        logger.error(f"Traceback: {traceback.format_exc()}")
        return False

async def test_existing_user_recognition():
    """Тестирование распознавания существующего пользователя."""
    try:
        logger.info("Тестирование распознавания существующего пользователя")
        
        # Создание mock объекта сообщения для существующего пользователя (ID 1, который мы создали ранее)
        mock_message = Mock()
        mock_message.from_user.id = 1
        mock_message.from_user.username = "existinguser"
        mock_message.from_user.first_name = "Existing"
        mock_message.from_user.last_name = "User"
        
        # Вызов команды /start
        response = await handle_start_command(mock_message)
        logger.info(f"Ответ команды /start для существующего пользователя: {response}")
        
        # Проверка, что пользователь был распознан как существующий
        if "С возвращением! Рад снова видеть вас в боте" in response:
            logger.info("✅ Существующий пользователь успешно распознан")
            return True
        else:
            logger.error("❌ Существующий пользователь не был распознан корректно")
            return False
        
    except Exception as e:
        logger.error(f"Ошибка при тестировании распознавания существующего пользователя: {str(e)}")
        import traceback
        logger.error(f"Traceback: {traceback.format_exc()}")
        return False

async def main():
    """Основная функция для запуска тестов."""
    logger.info("Начало тестирования регистрации пользователей")
    
    # Тест 1: Регистрация нового пользователя
    test1_result = await test_new_user_registration()
    
    # Тест 2: Распознавание существующего пользователя
    test2_result = await test_existing_user_recognition()
    
    if test1_result and test2_result:
        logger.info("✅ Все тесты пройдены успешно!")
    else:
        logger.error("❌ Некоторые тесты не пройдены")
        
    return test1_result and test2_result

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())