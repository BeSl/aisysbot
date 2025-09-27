"""
Пользовательские исключения для сервисов.
"""


class ServiceError(Exception):
    """Базовый класс для всех исключений сервисов."""
    pass


class LLMServiceError(ServiceError):
    """Исключение, возникающее при ошибках в LLM сервисе."""
    def __init__(self, message: str, original_exception: Exception = None):
        self.message = message
        self.original_exception = original_exception
        super().__init__(self.message)


class ReminderServiceError(ServiceError):
    """Исключение, возникающее при ошибках в Reminder сервисе."""
    def __init__(self, message: str, original_exception: Exception = None):
        self.message = message
        self.original_exception = original_exception
        super().__init__(self.message)


class WebExtractorServiceError(ServiceError):
    """Исключение, возникающее при ошибках в Web Extractor сервисе."""
    def __init__(self, message: str, original_exception: Exception = None):
        self.message = message
        self.original_exception = original_exception
        logger.error(f"WebExtractorServiceError: {message}")
        super().__init__(self.message)