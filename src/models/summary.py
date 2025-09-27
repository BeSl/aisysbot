"""
Модель суммаризации в приложении.
"""

class Summary:
    """Класс, представляющий суммаризацию в приложении."""
    
    def __init__(self, user_id, content, summary_text, link_id=None):
        """Инициализация суммаризации."""
        self.user_id = user_id
        self.content = content
        self.summary_text = summary_text
        self.link_id = link_id