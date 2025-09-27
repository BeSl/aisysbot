"""
Модель ссылки в базе данных.
"""

import logging
from typing import Optional, Dict, Any
from datetime import datetime

# Настройка логирования
logger = logging.getLogger(__name__)


class Link:
    """Класс, представляющий ссылку в базе данных."""
    
    def __init__(self, user_id: int, url: str, title: Optional[str] = None, 
                 description: Optional[str] = None, id: Optional[int] = None,
                 tags: Optional[Dict] = None, metadata: Optional[Dict[str, Any]] = None,
                 created_at: Optional[datetime] = None, updated_at: Optional[datetime] = None):
        """Инициализация ссылки."""
        self.id = id
        self.user_id = user_id
        self.url = url
        self.title = title
        self.description = description
        self.tags = tags or {}
        self.metadata = metadata or {}
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at
        logger.info(f"Инициализация ссылки для пользователя {user_id}")
    
    def save(self):
        """Сохранение ссылки в базе данных."""
        logger.info(f"Сохранение ссылки {self.url} в базе данных")
    
    def delete(self):
        """Удаление ссылки из базы данных."""
        logger.info(f"Удаление ссылки {self.url} из базе данных")
    
    def add_tag(self, tag: str):
        """Добавление тега к ссылке."""
        if not self.tags:
            self.tags = {}
        self.tags[tag] = True
        logger.info(f"Добавление тега {tag} к ссылке {self.url}")