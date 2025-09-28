"""
Тесты для функциональности истории напоминаний.
"""

import unittest
import sys
import os
from datetime import datetime, timedelta
from unittest.mock import Mock, patch

# Добавляем src в путь для импортов
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.database.repositories.reminder_repository import ReminderRepository
from src.services.reminder.reminder_service import ReminderService
from src.database.models.reminder import Reminder


class TestReminderHistory(unittest.TestCase):
    """Тесты для функциональности истории напоминаний."""

    def setUp(self):
        """Настройка тестов."""
        self.user_id = 123456789
        self.mock_db_connection = Mock()
        self.reminder_repository = ReminderRepository(self.mock_db_connection)
        self.reminder_service = ReminderService(self.reminder_repository)

    @patch('src.database.repositories.reminder_repository.DatabaseConnection')
    def test_get_reminder_history(self, mock_db_connection):
        """Тест получения истории напоминаний."""
        # Подготовка тестовых данных
        future_reminder = {
            'id': 1,
            'user_id': 1,  # внутренний ID пользователя
            'telegram_id': self.user_id,
            'title': 'Будущее напоминание',
            'description': 'Описание будущего напоминания',
            'remind_at': datetime.now() + timedelta(days=1),
            'recurrence_pattern': None,
            'is_active': True,
            'created_at': datetime.now(),
            'updated_at': None
        }
        
        past_reminder = {
            'id': 2,
            'user_id': 1,
            'telegram_id': self.user_id,
            'title': 'Прошедшее напоминание',
            'description': 'Описание прошедшего напоминания',
            'remind_at': datetime.now() - timedelta(days=1),
            'recurrence_pattern': None,
            'is_active': True,
            'created_at': datetime.now(),
            'updated_at': None
        }
        
        # Настраиваем моки
        mock_db_instance = Mock()
        mock_db_connection.return_value = mock_db_instance
        
        # Мок для проверки существования пользователя
        mock_db_instance.execute_single_query.return_value = {'id': 1}
        
        # Мок для получения будущих напоминаний
        mock_db_instance.execute_query.side_effect = [
            [future_reminder],  # будущие напоминания
            [past_reminder]     # прошедшие напоминания
        ]
        
        # Вызываем тестируемый метод
        reminders = self.reminder_repository.get_reminder_history(self.user_id, limit_future=1, limit_past=1)
        
        # Проверяем результаты
        self.assertEqual(len(reminders), 2)
        self.assertEqual(reminders[0].title, 'Будущее напоминание')
        self.assertEqual(reminders[1].title, 'Прошедшее напоминание')
        
        # Проверяем, что были вызваны правильные запросы
        self.assertEqual(mock_db_instance.execute_query.call_count, 2)

    def test_reminder_service_get_history(self):
        """Тест метода сервиса для получения истории напоминаний."""
        # Создаем мок для репозитория
        mock_repository = Mock()
        mock_repository.get_reminder_history.return_value = [
            Reminder(
                user_id=self.user_id,
                title="Тестовое напоминание",
                remind_at=datetime.now() + timedelta(days=1)
            )
        ]
        
        # Создаем сервис с моком репозитория
        service = ReminderService(mock_repository)
        
        # Вызываем тестируемый метод
        reminders = service.get_reminder_history(self.user_id)
        
        # Проверяем результаты
        self.assertEqual(len(reminders), 1)
        self.assertEqual(reminders[0].title, "Тестовое напоминание")
        mock_repository.get_reminder_history.assert_called_once_with(self.user_id, 10, 5)


if __name__ == '__main__':
    unittest.main()