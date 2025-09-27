"""
Модель напоминания в приложении.
"""

class Reminder:
    """Класс, представляющий напоминание в приложении."""
    
    def __init__(self, user_id, title, description=None, remind_at=None):
        """Инициализация напоминания."""
        self.user_id = user_id
        self.title = title
        self.description = description
        self.remind_at = remind_at