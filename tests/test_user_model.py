"""
Тесты для модели пользователя.
"""

import unittest
import sys
import os
from datetime import datetime

# Добавляем src в путь для импортов
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.database.models.user import User


class TestUserModel(unittest.TestCase):
    """Тесты для модели пользователя."""

    def test_user_creation(self):
        """Тест создания пользователя."""
        telegram_id = 123456789
        username = "testuser"
        first_name = "Test"
        last_name = "User"
        
        user = User(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name,
            last_name=last_name
        )
        
        self.assertEqual(user.telegram_id, telegram_id)
        self.assertEqual(user.username, username)
        self.assertEqual(user.first_name, first_name)
        self.assertEqual(user.last_name, last_name)
        self.assertIsNotNone(user.created_at)
        self.assertIsInstance(user.created_at, datetime)
        self.assertIsNone(user.last_active)
        self.assertEqual(user.settings, {})

    def test_user_creation_with_optional_parameters(self):
        """Тест создания пользователя с дополнительными параметрами."""
        telegram_id = 123456789
        settings = {"language": "ru", "notifications": True}
        
        user = User(
            telegram_id=telegram_id,
            settings=settings
        )
        
        self.assertEqual(user.telegram_id, telegram_id)
        self.assertIsNone(user.username)
        self.assertIsNone(user.first_name)
        self.assertIsNone(user.last_name)
        self.assertEqual(user.settings, settings)

    def test_user_save_method(self):
        """Тест метода сохранения пользователя."""
        user = User(telegram_id=123456789)
        # Метод save() в текущей реализации только логирует действие
        # В реальной реализации он будет сохранять пользователя в базе данных
        user.save()  # Не должно вызывать исключений

    def test_user_delete_method(self):
        """Тест метода удаления пользователя."""
        user = User(telegram_id=123456789)
        # Метод delete() в текущей реализации только логирует действие
        # В реальной реализации он будет удалять пользователя из базы данных
        user.delete()  # Не должно вызывать исключений


if __name__ == '__main__':
    unittest.main()