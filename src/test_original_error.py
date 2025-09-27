"""
Тестовый скрипт для проверки воспроизведения и исправления оригинальной ошибки.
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

def test_original_error_scenario():
    """Тестирование сценария оригинальной ошибки."""
    try:
        logger.info("Тестирование сценария оригинальной ошибки")
        logger.info("Попытка создать ссылку для пользователя 526930654 (которого нет в таблице users)")
        
        # Создание подключения к базе данных
        link_repository = LinkRepository()
        
        # Создание ссылки с тем же пользователем, что и в оригинальной ошибке
        link = Link(
            user_id=526930654,  # Пользователь из оригинальной ошибки
            url='https://github.com/BeSl/commitet',
            title='GitHub - BeSl/commitet: кабинет для фиксации изменений разработок по 1с',
            description='кабинет для фиксации изменений разработок по 1с. Contribute to BeSl/commitet development by creating an account on GitHub.'
        )
        
        # Попытка сохранить ссылку через репозиторий (наш исправленный код)
        try:
            saved_link = link_repository.create(link)
            logger.error("Ошибка: Ссылка была создана для несуществующего пользователя")
            return False
        except EntityCreationError as e:
            logger.info(f"Ожидаемая ошибка при создании ссылки: {str(e)}")
            logger.info("✅ Исправление работает корректно - ссылка не создана для несуществующего пользователя")
            return True
        except Exception as e:
            logger.error(f"Неожиданная ошибка: {str(e)}")
            return False
        
    except Exception as e:
        logger.error(f"Ошибка при тестировании сценария оригинальной ошибки: {str(e)}")
        return False

if __name__ == "__main__":
    result = test_original_error_scenario()
    
    if result:
        logger.info("✅ Тест пройден успешно! Исправление работает корректно.")
    else:
        logger.error("❌ Тест не пройден")