"""
Модель напоминания в базе данных.
"""

import logging
from typing import Optional
from datetime import datetime

# Настройка логирования
logger = logging.getLogger(__name__)


class Reminder:
    """Класс, представляющий напоминание в базе данных."""
    
    def __init__(self, user_id: int, title: str, description: Optional[str] = None, 
                 remind_at: Optional[datetime] = None, id: Optional[int] = None,
                 is_active: bool = True, created_at: Optional[datetime] = None,
                 updated_at: Optional[datetime] = None, recurrence_pattern: Optional[str] = None):
        """Инициализация напоминания."""
        self.id = id
        self.user_id = user_id
        self.title = title
        self.description = description
        self.remind_at = remind_at
        self.active = is_active
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at
        self.recurrence_pattern = recurrence_pattern
        logger.info(f"Инициализация напоминания для пользователя {user_id}")
    
    def save(self):
        """Сохранение напоминания в базе данных."""
        logger.info(f"Сохранение напоминания '{self.title}' в базе данных")
    
    def delete(self):
        """Удаление напоминания из базы данных."""
        logger.info(f"Удаление напоминания '{self.title}' из базе данных")
    
    def is_active(self):
        """Проверка, активно ли напоминание."""
        logger.info(f"Проверка активности напоминания '{self.title}'")
        return self.active