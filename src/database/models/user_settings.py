"""
Модель пользовательских настроек в базе данных.
"""

import logging
from typing import Optional
from datetime import datetime

# Настройка логирования
logger = logging.getLogger(__name__)


class UserSettings:
    """Класс, представляющий пользовательские настройки в базе данных."""
    
    def __init__(self, user_id: int, setting_key: str, setting_value: str, 
                 id: Optional[int] = None, updated_at: Optional[datetime] = None):
        """Инициализация пользовательских настроек."""
        self.id = id
        self.user_id = user_id
        self.setting_key = setting_key
        self.setting_value = setting_value
        self.updated_at = updated_at or datetime.now()
        logger.info(f"Инициализация настроек пользователя {user_id}")
    
    def save(self):
        """Сохранение настроек в базе данных."""
        logger.info(f"Сохранение настроек {self.setting_key} в базе данных")
    
    def delete(self):
        """Удаление настроек из базы данных."""
        logger.info(f"Удаление настроек {self.setting_key} из базы данных")
    
    def update_value(self, new_value: str):
        """Обновление значения настройки."""
        logger.info(f"Обновление значения настройки {self.setting_key}")
        self.setting_value = new_value
        self.updated_at = datetime.now()