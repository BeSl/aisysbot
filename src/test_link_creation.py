"""
Тестовый скрипт для проверки создания ссылок с несуществующими пользователями.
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

from src.database.models.link import Link
from src.database.repositories.link_repository import LinkRepository
from src.database.exceptions import EntityCreationError

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def test_link_creation_with_nonexistent_user():
    """Тестирование создания ссылки с несуществующим пользователем."""
    try:
        logger.info("Тестирование создания ссылки с несуществующим пользователем")
        
        # Создание подключения к базе данных
        link_repository = LinkRepository()
        
        # Создание ссылки с несуществующим пользователем
        link = Link(
            user_id=999999999,  # Несуществующий пользователь
            url="https://example.com",
            title="Test Link",
            description="Test Description"
        )
        
        # Попытка сохранить ссылку
        try:
            saved_link = link_repository.create(link)
            logger.error("Ошибка: Ссылка была создана для несуществующего пользователя")
            return False
        except EntityCreationError as e:
            logger.info(f"Ожидаемая ошибка при создании ссылки: {str(e)}")
            return True
        except Exception as e:
            logger.error(f"Неожиданная ошибка: {str(e)}")
            return False
        
    except Exception as e:
        logger.error(f"Ошибка при тестировании создания ссылки: {str(e)}")
        return False

def test_link_creation_with_existing_user():
    """Тестирование создания ссылки с существующим пользователем."""
    try:
        logger.info("Тестирование создания ссылки с существующим пользователем")
        
        # Создание подключения к базе данных
        link_repository = LinkRepository()
        
        # Создание ссылки с существующим пользователем (1 - это пользователь, которого мы создали ранее)
        link = Link(
            user_id=1,  # Существующий пользователь
            url="https://example.com/test",
            title="Test Link 2",
            description="Test Description 2"
        )
        
        # Попытка сохранить ссылку
        try:
            saved_link = link_repository.create(link)
            logger.info(f"Ссылка успешно создана с ID {saved_link.id}")
            return True
        except Exception as e:
            logger.error(f"Ошибка при создании ссылки с существующим пользователем: {str(e)}")
            return False
        
    except Exception as e:
        logger.error(f"Ошибка при тестировании создания ссылки: {str(e)}")
        return False

if __name__ == "__main__":
    # Тест 1: Попытка создать ссылку с несуществующим пользователем
    test1_result = test_link_creation_with_nonexistent_user()
    
    # Тест 2: Попытка создать ссылку с существующим пользователем
    test2_result = test_link_creation_with_existing_user()
    
    if test1_result and test2_result:
        logger.info("Все тесты пройдены успешно!")
    else:
        logger.error("Некоторые тесты не пройдены")