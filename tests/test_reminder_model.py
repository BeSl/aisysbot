"""
Тесты для модели напоминания.
"""

import unittest
import sys
import os
from datetime import datetime, timedelta

# Добавляем src в путь для импортов
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.database.models.reminder import Reminder


class TestReminderModel(unittest.TestCase):
    """Тесты для модели напоминания."""

    def test_reminder_creation(self):
        """Тест создания напоминания."""
        user_id = 123456789
        title = "Встреча с командой"
        description = "Обсудить планы на следующий спринт"
        remind_at = datetime.now() + timedelta(days=1)
        
        reminder = Reminder(
            user_id=user_id,
            title=title,
            description=description,
            remind_at=remind_at
        )
        
        self.assertEqual(reminder.user_id, user_id)
        self.assertEqual(reminder.title, title)
        self.assertEqual(reminder.description, description)
        self.assertEqual(reminder.remind_at, remind_at)
        self.assertTrue(reminder.active)
        self.assertIsNotNone(reminder.created_at)
        self.assertIsInstance(reminder.created_at, datetime)
        self.assertIsNone(reminder.updated_at)
        self.assertIsNone(reminder.recurrence_pattern)

    def test_reminder_creation_with_optional_parameters(self):
        """Тест создания напоминания с дополнительными параметрами."""
        user_id = 123456789
        title = "Встреча с командой"
        recurrence_pattern = "daily"
        is_active = False
        
        reminder = Reminder(
            user_id=user_id,
            title=title,
            recurrence_pattern=recurrence_pattern,
            is_active=is_active
        )
        
        self.assertEqual(reminder.user_id, user_id)
        self.assertEqual(reminder.title, title)
        self.assertIsNone(reminder.description)
        self.assertIsNone(reminder.remind_at)
        self.assertEqual(reminder.recurrence_pattern, recurrence_pattern)
        self.assertFalse(reminder.active)

    def test_reminder_is_active_method(self):
        """Тест метода проверки активности напоминания."""
        reminder = Reminder(user_id=123456789, title="Тест")
        
        # По умолчанию напоминание активно
        self.assertTrue(reminder.is_active())
        
        # Создаем неактивное напоминание
        inactive_reminder = Reminder(user_id=123456789, title="Тест", is_active=False)
        self.assertFalse(inactive_reminder.is_active())

    def test_reminder_save_method(self):
        """Тест метода сохранения напоминания."""
        reminder = Reminder(user_id=123456789, title="Тест")
        # Метод save() в текущей реализации только логирует действие
        # В реальной реализации он будет сохранять напоминание в базе данных
        reminder.save()  # Не должно вызывать исключений

    def test_reminder_delete_method(self):
        """Тест метода удаления напоминания."""
        reminder = Reminder(user_id=123456789, title="Тест")
        # Метод delete() в текущей реализации только логирует действие
        # В реальной реализации он будет удалять напоминание из базы данных
        reminder.delete()  # Не должно вызывать исключений


if __name__ == '__main__':
    unittest.main()