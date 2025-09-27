"""
Обработчик команды /link.
"""

import logging
import re
from typing import Any

from src.services.web_extractor.web_extractor_service import WebExtractorService
from src.database.repositories.link_repository import LinkRepository
from src.database.models.link import Link
from src.services.exceptions import WebExtractorServiceError
from src.database.exceptions import EntityCreationError

# Настройка логирования
logger = logging.getLogger(__name__)


async def handle_link_command(message: Any) -> str:
    """
    Асинхронная функция для обработки команды /link.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        str: Сообщение о результате сохранения ссылки
    """
    try:
        logger.info(f"Обработка команды /link от пользователя {message.from_user.id}")
        
        # Извлечение URL из текста команды (без "/link ")
        command_text = message.text[6:].strip() if message.text.startswith('/link ') else message.text[5:].strip()
        
        if not command_text:
            logger.warning(f"Пользователь {message.from_user.id} отправил пустую команду /link")
            return "Пожалуйста, укажите URL ссылки. Пример: /link https://example.com/article"
        
        # Простая валидация URL (в реальной реализации может потребоваться более строгая проверка)
        url_pattern = re.compile(
            r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        )
        url_match = url_pattern.search(command_text)
        
        if not url_match:
            logger.warning(f"Пользователь {message.from_user.id} отправил некорректный URL в команде /link")
            return "Пожалуйста, укажите корректный URL. Пример: /link https://example.com/article"
        
        url = url_match.group(0)
        user_id = message.from_user.id
        
        # Использование WebExtractorService для извлечения информации из ссылки
        web_extractor_service = WebExtractorService()
        try:
            extracted_content = web_extractor_service.extract_content(url)
            title = extracted_content.get('title', None)
            description = extracted_content.get('description', None)
        except WebExtractorServiceError as e:
            logger.error(f"Ошибка при извлечении контента из ссылки {url} для пользователя {user_id}: {str(e)}")
            # Даже если не удалось извлечь контент, все равно сохраняем ссылку
            title = None
            description = None
        
        # Создание объекта ссылки
        link = Link(user_id=user_id, url=url, title=title, description=description)
        
        # Сохранение ссылки через LinkRepository
        link_repository = LinkRepository()
        try:
            created_link = link_repository.create(link)
            logger.info(f"Ссылка {url} успешно сохранена для пользователя {user_id} с ID {created_link.id}")
            
            # Формирование сообщения о результате
            response_message = f"Ссылка успешно сохранена:\n\n{url}"
            if title:
                response_message += f"\n\nЗаголовок: {title}"
            if description:
                response_message += f"\n\nОписание: {description}"
        except EntityCreationError as e:
            logger.error(f"Ошибка при сохранении ссылки {url} для пользователя {user_id}: {str(e)}")
            response_message = "Произошла ошибка при сохранении ссылки. Пожалуйста, попробуйте позже."
        
        logger.info(f"Команда /link успешно обработана для пользователя {message.from_user.id}")
        return response_message
        
    except Exception as e:
        logger.error(f"Ошибка при обработке команды /link для пользователя {message.from_user.id}: {str(e)}")
        return "Произошла ошибка при обработке вашей команды. Пожалуйста, попробуйте позже."