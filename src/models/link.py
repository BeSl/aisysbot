"""
Модель ссылки в приложении.
"""

class Link:
    """Класс, представляющий ссылку в приложении."""
    
    def __init__(self, user_id, url, title=None, description=None):
        """Инициализация ссылки."""
        self.user_id = user_id
        self.url = url
        self.title = title
        self.description = description