"""
Модель пользователя приложения.
"""

class User:
    """Класс, представляющий пользователя в приложении."""
    
    def __init__(self, telegram_id, username=None, first_name=None, last_name=None):
        """Инициализация пользователя."""
        self.telegram_id = telegram_id
        self.username = username
        self.first_name = first_name
        self.last_name = last_name