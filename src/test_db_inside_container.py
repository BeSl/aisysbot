"""
Тестовый скрипт для проверки соединения с базой данных внутри контейнера.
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
        logger.info(f"Подключение успешно установлено. Версия PostgreSQL: {result[0]['version'] if result else 'Неизвестно'}")
        
        # Тест создания таблицы (если не существует)
        db.execute_update("""
            CREATE TABLE IF NOT EXISTS test_table (
                id SERIAL PRIMARY KEY,
                test_data VARCHAR(255)
            )
        """)
        logger.info("Таблица test_table создана или уже существует")
        
        # Тест вставки данных
        db.execute_update(
            "INSERT INTO test_table (test_data) VALUES (%s)",
            ("Тестовые данные",)
        )
        logger.info("Тестовые данные вставлены")
        
        # Тест выборки данных
        results = db.execute_query("SELECT * FROM test_table WHERE test_data = %s", ("Тестовые данные",))
        logger.info(f"Выбрано {len(results)} записей из test_table")
        
        # Закрытие соединения
        db.disconnect()
        logger.info("Тест соединения с базой данных успешно завершен")
        
    except Exception as e:
        logger.error(f"Ошибка при тестировании соединения с базой данных: {str(e)}")
        raise

if __name__ == "__main__":
    test_database_connection()