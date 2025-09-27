"""
Модель суммаризации в базе данных.
"""

import logging
from typing import Optional, Dict, Any
from datetime import datetime

# Настройка логирования
logger = logging.getLogger(__name__)


class Summary:
    """Класс, представляющий суммаризацию в базе данных."""
    
    def __init__(self, user_id: int, content: str, summary_text: str, link_id: Optional[int] = None,
                 id: Optional[int] = None, content_type: str = "text", 
                 summary_metadata: Optional[Dict[str, Any]] = None, created_at: Optional[datetime] = None):
        """Инициализация суммаризации."""
        self.id = id
        self.user_id = user_id
        self.content = content
        self.summary_text = summary_text
        self.link_id = link_id
        self.content_type = content_type
        self.summary_metadata = summary_metadata or {}
        self.created_at = created_at or datetime.now()
        logger.info(f"Инициализация суммаризации для пользователя {user_id}")
    
    def save(self):
        """Сохранение суммаризации в базе данных."""
        logger.info("Сохранение суммаризации в базе данных")
    
    def delete(self):
        """Удаление суммаризации из базы данных."""
        logger.info("Удаление суммаризации из базе данных")
    
    def get_content_type(self):
        """Определение типа контента."""
        logger.info("Определение типа контента")
        return self.content_type