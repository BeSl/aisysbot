"""
Тестовый скрипт для проверки исправления проверки пользователей.
"""

import os
import sys
import logging

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

# Set environment variables for database connection (these match the docker-compose setup)
os.environ['DATABASE_HOST'] = 'postgres'
os.environ['DATABASE_PORT'] = '5432'
os.environ['DATABASE_NAME'] = 'bot_assistant'
os.environ['DATABASE_USER'] = 'bot_user'
os.environ['DATABASE_PASSWORD'] = 'bot_password'

from src.database.models.reminder import Reminder
from src.database.repositories.reminder_repository import ReminderRepository
from src.database.exceptions import EntityCreationError

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def test_user_check_with_telegram_id():
    """Тестирование проверки пользователя по Telegram ID."""
    try:
        logger.info("Тестирование проверки пользователя по Telegram ID")
        
        # Создание подключения к базе данных
        reminder_repository = ReminderRepository()
        
        # Создание напоминания с Telegram ID пользователя (526930654 - это тестовый пользователь, которого мы создали ранее)
        reminder = Reminder(
            user_id=526930654,  # Telegram ID пользователя
            title="Test Reminder",
            description="Test Description"
        )
        
        # Попытка сохранить напоминание
        try:
            saved_reminder = reminder_repository.create(reminder)
            logger.info(f"✅ Напоминание успешно создано с ID {saved_reminder.id}")
            return True
        except EntityCreationError as e:
            logger.error(f"❌ Ошибка при создании напоминания: {str(e)}")
            return False
        except Exception as e:
            logger.error(f"❌ Неожиданная ошибка: {str(e)}")
            return False
        
    except Exception as e:
        logger.error(f"Ошибка при тестировании проверки пользователя: {str(e)}")
        return False

def test_user_check_with_nonexistent_telegram_id():
    """Тестирование проверки несуществующего пользователя по Telegram ID."""
    try:
        logger.info("Тестирование проверки несуществующего пользователя по Telegram ID")
        
        # Создание подключения к базе данных
        reminder_repository = ReminderRepository()
        
        # Создание напоминания с несуществующим Telegram ID пользователя
        reminder = Reminder(
            user_id=999999999,  # Несуществующий Telegram ID
            title="Test Reminder",
            description="Test Description"
        )
        
        # Попытка сохранить напоминание
        try:
            saved_reminder = reminder_repository.create(reminder)
            logger.error("❌ Напоминание было создано для несуществующего пользователя")
            return False
        except EntityCreationError as e:
            logger.info(f"✅ Ожидаемая ошибка при создании напоминания: {str(e)}")
            return True
        except Exception as e:
            logger.error(f"❌ Неожиданная ошибка: {str(e)}")
            return False
        
    except Exception as e:
        logger.error(f"Ошибка при тестировании проверки несуществующего пользователя: {str(e)}")
        return False

if __name__ == "__main__":
    # Тест 1: Проверка существующего пользователя по Telegram ID
    test1_result = test_user_check_with_telegram_id()
    
    # Тест 2: Проверка несуществующего пользователя по Telegram ID
    test2_result = test_user_check_with_nonexistent_telegram_id()
    
    if test1_result and test2_result:
        logger.info("✅ Все тесты пройдены успешно!")
    else:
        logger.error("❌ Некоторые тесты не пройдены")