"""
Основной файл для работы с базой данных.
Содержит логику подключения и взаимодействия с PostgreSQL.
"""

import logging
import psycopg2
from psycopg2.extras import RealDictCursor
from typing import Optional, Any
from src.config.config_loader import ConfigLoader

# Настройка логирования
logger = logging.getLogger(__name__)


class DatabaseConnection:
    """Класс для управления подключением к базе данных."""
    
    def __init__(self, config_loader: Optional[ConfigLoader] = None):
        """Инициализация подключения к базой данных."""
        self.config_loader = config_loader or ConfigLoader()
        self.connection = None
        self.cursor = None
        logger.info("Инициализация подключения к базе данных")
    
    def connect(self) -> None:
        """Установка соединения с базой данных."""
        try:
            db_host = self.config_loader.get_setting('database.host', 'localhost')
            db_port = self.config_loader.get_setting('database.port', 5432)
            db_name = self.config_loader.get_setting('database.name', 'bot_assistant')
            db_user = self.config_loader.get_setting('database.user', 'bot_user')
            db_password = self.config_loader.get_setting('database.password', 'bot_password')
            
            logger.info(f"Установка соединения с базой данных {db_name} на {db_host}:{db_port}")
            logger.info(f"Параметры подключения: host={db_host}, port={db_port}, database={db_name}, user={db_user}")
            
            self.connection = psycopg2.connect(
                host=db_host,
                port=db_port,
                database=db_name,
                user=db_user,
                password=db_password,
                cursor_factory=RealDictCursor
            )
            self.cursor = self.connection.cursor()
            logger.info("Соединение с базой данных успешно установлено")
        except Exception as e:
            logger.error(f"Ошибка при установке соединения с базой данных: {str(e)}")
            raise
    
    def _ensure_connection(self) -> None:
        """Проверка и установка соединения, если оно не активно."""
        logger.info(f"Проверка соединения: connection={self.connection is not None}, cursor={self.cursor is not None}")
        if not self.connection or not self.cursor:
            logger.info("Соединение отсутствует, устанавливаем новое соединение")
            self.connect()
            logger.info(f"После подключения: connection={self.connection is not None}, cursor={self.cursor is not None}")
    
    def disconnect(self) -> None:
        """Закрытие соединения с базой данных."""
        try:
            if self.cursor:
                self.cursor.close()
            if self.connection:
                self.connection.close()
            logger.info("Соединение с базой данных успешно закрыто")
        except Exception as e:
            logger.error(f"Ошибка при закрытии соединения с базой данных: {str(e)}")
    
    def execute_query(self, query: str, params: Optional[tuple] = None) -> list:
        """Выполнение SELECT запроса."""
        self._ensure_connection()
        
        if not self.cursor:
            raise Exception("Не удалось установить соединение с базой данных")
        
        try:
            logger.info(f"Выполнение запроса: {query}")
            self.cursor.execute(query, params)
            return self.cursor.fetchall()
        except Exception as e:
            logger.error(f"Ошибка при выполнении запроса: {str(e)}")
            raise
    
    def execute_update(self, query: str, params: Optional[tuple] = None) -> int:
        """Выполнение INSERT, UPDATE, DELETE запроса."""
        self._ensure_connection()
        
        if not self.connection or not self.cursor:
            raise Exception("Не удалось установить соединение с базой данных")
        
        try:
            logger.info(f"Выполнение обновления: {query}")
            self.cursor.execute(query, params)
            self.connection.commit()
            return self.cursor.rowcount
        except Exception as e:
            if self.connection:
                self.connection.rollback()
            logger.error(f"Ошибка при выполнении обновления: {str(e)}")
            raise
    
    def execute_single_query(self, query: str, params: Optional[tuple] = None) -> Optional[Any]:
        """Выполнение запроса, возвращающего одну запись."""
        self._ensure_connection()
        
        if not self.cursor:
            raise Exception("Не удалось установить соединение с базой данных")
        
        try:
            logger.info(f"Выполнение запроса одной записи: {query}")
            self.cursor.execute(query, params)
            result = self.cursor.fetchone()
            return result
        except Exception as e:
            logger.error(f"Ошибка при выполнении запроса одной записи: {str(e)}")
            raise