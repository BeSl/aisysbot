"""
Тесты для репозитория пользователей.
"""

import unittest
import sys
import os
from unittest.mock import Mock, patch

# Добавляем src в путь для импортов
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.database.repositories.user_repository import UserRepository
from src.database.models.user import User


class TestUserRepository(unittest.TestCase):
    """Тесты для репозитория пользователей."""

    def setUp(self):
        """Настройка перед каждым тестом."""
        self.mock_db_connection = Mock()
        self.user_repository = UserRepository(self.mock_db_connection)

    def test_user_repository_initialization(self):
        """Тест инициализации репозитория пользователей."""
        self.assertIsNotNone(self.user_repository)
        self.assertEqual(self.user_repository.db, self.mock_db_connection)

    @patch('src.database.repositories.user_repository.DatabaseConnection')
    def test_user_repository_initialization_without_db(self, mock_db_connection_class):
        """Тест инициализации репозитория пользователей без передачи соединения."""
        mock_db_instance = Mock()
        mock_db_connection_class.return_value = mock_db_instance
        
        user_repository = UserRepository()
        
        self.assertIsNotNone(user_repository)
        mock_db_connection_class.assert_called_once()

    def test_create_user(self):
        """Тест создания пользователя."""
        user = User(telegram_id=123456789, username="testuser")
        
        # Настраиваем мок для возврата ID
        mock_result = {'id': 1}
        self.mock_db_connection.execute_single_query.return_value = mock_result
        
        created_user = self.user_repository.create(user)
        
        self.assertEqual(created_user.id, 1)
        self.assertEqual(created_user.telegram_id, 123456789)
        self.assertEqual(created_user.username, "testuser")
        
        # Проверяем, что был вызван правильный SQL запрос
        self.mock_db_connection.execute_single_query.assert_called_once()

    def test_get_user_by_id(self):
        """Тест получения пользователя по ID."""
        # Настраиваем мок для возврата данных пользователя
        mock_result = {
            'id': 1,
            'telegram_id': 123456789,
            'username': 'testuser',
            'first_name': 'Test',
            'last_name': 'User',
            'created_at': None,
            'last_active': None,
            'settings': {}
        }
        self.mock_db_connection.execute_single_query.return_value = mock_result
        
        user = self.user_repository.get_by_id(1)
        
        self.assertEqual(user.id, 1)
        self.assertEqual(user.telegram_id, 123456789)
        self.assertEqual(user.username, "testuser")
        self.assertEqual(user.first_name, "Test")
        self.assertEqual(user.last_name, "User")
        
        # Проверяем, что был вызван правильный SQL запрос
        self.mock_db_connection.execute_single_query.assert_called_once()

    def test_get_user_by_id_not_found(self):
        """Тест получения несуществующего пользователя по ID."""
        # Настраиваем мок для возврата None
        self.mock_db_connection.execute_single_query.return_value = None
        
        with self.assertRaises(Exception):
            self.user_repository.get_by_id(999)
        
        # Проверяем, что был вызван правильный SQL запрос
        self.mock_db_connection.execute_single_query.assert_called_once()

    def test_update_user(self):
        """Тест обновления пользователя."""
        user = User(
            id=1,
            telegram_id=123456789,
            username="updateduser"
        )
        
        updated_user = self.user_repository.update(user)
        
        self.assertEqual(updated_user.id, 1)
        self.assertEqual(updated_user.telegram_id, 123456789)
        self.assertEqual(updated_user.username, "updateduser")
        
        # Проверяем, что был вызван правильный SQL запрос
        self.mock_db_connection.execute_update.assert_called_once()

    def test_update_user_without_id(self):
        """Тест обновления пользователя без ID."""
        user = User(telegram_id=123456789, username="testuser")
        
        with self.assertRaises(Exception):
            self.user_repository.update(user)

    def test_delete_user(self):
        """Тест удаления пользователя."""
        user = User(id=1, telegram_id=123456789)
        
        self.user_repository.delete(user)
        
        # Проверяем, что был вызван правильный SQL запрос
        self.mock_db_connection.execute_update.assert_called_once()

    def test_delete_user_without_id(self):
        """Тест удаления пользователя без ID."""
        user = User(telegram_id=123456789)
        
        with self.assertRaises(Exception):
            self.user_repository.delete(user)


if __name__ == '__main__':
    unittest.main()