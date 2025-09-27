"""
Тестовый скрипт для проверки соединения с базой данных.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

import logging
from src.database.database import DatabaseConnection

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def test_database_connection():
    """Тестирование соединения с базой данных."""
    try:
        logger.info("Тестирование соединения с базой данных")
        
        # Создание подключения к базе данных
        db = DatabaseConnection()
        
        # Выполнение простого запроса
        result = db.execute_query("SELECT version()")
        logger.info(f"Подключение успешно установлено. Версия PostgreSQL: {result[0][0] if result else 'Неизвестно'}")
        
        # Закрытие соединения
        db.disconnect()
        logger.info("Тест соединения с базой данных успешно завершен")
        
    except Exception as e:
        logger.error(f"Ошибка при тестировании соединения с базой данных: {str(e)}")
        raise

if __name__ == "__main__":
    test_database_connection()