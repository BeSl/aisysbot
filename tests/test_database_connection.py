"""
Тесты для проверки подключения к базе данных.
"""

import unittest
import sys
import os

# Добавляем src в путь для импортов
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.database.database import DatabaseConnection
from src.config.config_loader import ConfigLoader


class TestDatabaseConnection(unittest.TestCase):
    """Тесты для проверки подключения к базе данных."""

    def setUp(self):
        """Настройка перед каждым тестом."""
        self.config_loader = ConfigLoader()
        self.db_connection = DatabaseConnection(self.config_loader)

    def test_database_connection_initialization(self):
        """Тест инициализации подключения к базе данных."""
        self.assertIsNotNone(self.db_connection)
        self.assertIsNone(self.db_connection.connection)
        self.assertIsNone(self.db_connection.cursor)

    def test_database_connect_and_disconnect(self):
        """Тест подключения и отключения от базы данных."""
        # Этот тест будет работать только если есть доступ к базе данных
        # В реальных условиях здесь нужно использовать моки
        pass

    def test_execute_query_without_connection(self):
        """Тест выполнения запроса без подключения."""
        with self.assertRaises(Exception):
            self.db_connection.execute_query("SELECT 1")


if __name__ == '__main__':
    unittest.main()