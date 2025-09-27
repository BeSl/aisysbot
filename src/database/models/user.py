"""
Модель пользователя в базе данных.
"""

import logging
from typing import Optional
from datetime import datetime

# Настройка логирования
logger = logging.getLogger(__name__)


class User:
    """Класс, представляющий пользователя в базе данных."""
    
    def __init__(self, telegram_id: int, username: Optional[str] = None, 
                 first_name: Optional[str] = None, last_name: Optional[str] = None,
                 id: Optional[int] = None, created_at: Optional[datetime] = None, 
                 last_active: Optional[datetime] = None, settings: Optional[dict] = None):
        """Инициализация пользователя."""
        self.id = id
        self.telegram_id = telegram_id
        self.username = username
        self.first_name = first_name
        self.last_name = last_name
        self.created_at = created_at or datetime.now()
        self.last_active = last_active
        self.settings = settings or {}
        logger.info(f"Инициализация пользователя с Telegram ID {telegram_id}")
    
    def save(self):
        """Сохранение пользователя в базе данных."""
        logger.info(f"Сохранение пользователя {self.telegram_id} в базе данных")
    
    def delete(self):
        """Удаление пользователя из базы данных."""
        logger.info(f"Удаление пользователя {self.telegram_id} из базы данных")