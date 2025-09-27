"""
Обработчик команды /summary.
"""

import logging
import re
from typing import Any

from src.services.llm.ollama_service import OllamaService
from src.services.web_extractor.web_extractor_service import WebExtractorService
from src.services.exceptions import LLMServiceError, WebExtractorServiceError

# Настройка логирования
logger = logging.getLogger(__name__)


async def handle_summary_command(message: Any) -> str:
    """
    Асинхронная функция для обработки команды /summary.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        str: Сообщение с суммаризацией текста или контента по ссылке
    """
    try:
        logger.info(f"Обработка команды /summary от пользователя {message.from_user.id}")
        
        # Извлечение текста команды (без "/summary ")
        command_text = message.text[9:].strip() if message.text.startswith('/summary ') else message.text[8:].strip()
        
        if not command_text:
            logger.warning(f"Пользователь {message.from_user.id} отправил пустую команду /summary")
            return "Пожалуйста, укажите текст для суммаризации или URL ссылки. Пример: /summary Кратко опиши основные идеи этой статьи..."
        
        # Определение, является ли текст URL
        url_pattern = re.compile(
            r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        )
        url_match = url_pattern.search(command_text)
        
        if url_match:
            # Обработка URL
            url = url_match.group(0)
            return await _summarize_url(message.from_user.id, url)
        else:
            # Обработка текста
            return await _summarize_text(message.from_user.id, command_text)
        
    except Exception as e:
        logger.error(f"Ошибка при обработке команды /summary для пользователя {message.from_user.id}: {str(e)}")
        return "Произошла ошибка при обработке вашей команды. Пожалуйста, попробуйте позже."


async def _summarize_url(user_id: int, url: str) -> str:
    """
    Асинхронная функция для суммаризации контента по URL.
    
    Args:
        user_id: Идентификатор пользователя
        url: URL для суммаризации
        
    Returns:
        str: Сообщение с суммаризацией контента по ссылке
    """
    try:
        logger.info(f"Суммаризация контента по URL {url} для пользователя {user_id}")
        
        # Использование WebExtractorService для извлечения контента из ссылки
        web_extractor_service = WebExtractorService()
        try:
            extracted_content = web_extractor_service.extract_content(url)
            content = extracted_content.get('text_content', '')
            title = extracted_content.get('title', '')
        except WebExtractorServiceError as e:
            logger.error(f"Ошибка при извлечении контента из ссылки {url} для пользователя {user_id}: {str(e)}")
            return f"Не удалось извлечь контент из ссылки {url}. Пожалуйста, проверьте URL и попробуйте позже."
        
        if not content:
            logger.warning(f"Не удалось извлечь текстовый контент из ссылки {url} для пользователя {user_id}")
            return f"Не удалось извлечь текстовый контент из ссылки {url}."
        
        # Ограничение длины контента для суммаризации (в реальной реализации может потребоваться более 
        # сложная обработка больших текстов)
        max_content_length = 10000
        if len(content) > max_content_length:
            content = content[:max_content_length]
            logger.info(f"Контент усечен до {max_content_length} символов для пользователя {user_id}")
        
        # Использование LLMService для генерации суммаризации
        llm_service = OllamaService()
        try:
            summary = llm_service.summarize_text(content)
            logger.info(f"Суммаризация контента по URL {url} успешно выполнена для пользователя {user_id}")
            
            # Формирование сообщения с суммаризацией
            response_message = f"Суммаризация контента по ссылке {url}"
            if title:
                response_message += f"\n\nЗаголовок: {title}"
            response_message += f"\n\n{summary}"
            return response_message
        except LLMServiceError as e:
            logger.error(f"Ошибка при суммаризации контента по URL {url} для пользователя {user_id}: {str(e)}")
            return "Произошла ошибка при генерации суммаризации. Пожалуйста, попробуйте позже."
            
    except Exception as e:
        logger.error(f"Ошибка при суммаризации контента по URL {url} для пользователя {user_id}: {str(e)}")
        return "Произошла ошибка при обработке вашей команды. Пожалуйста, попробуйте позже."


async def _summarize_text(user_id: int, text: str) -> str:
    """
    Асинхронная функция для суммаризации текста.
    
    Args:
        user_id: Идентификатор пользователя
        text: Текст для суммаризации
        
    Returns:
        str: Сообщение с суммаризацией текста
    """
    try:
        logger.info(f"Суммаризация текста для пользователя {user_id}")
        
        # Ограничение длины текста для суммаризации (в реальной реализации может потребоваться более 
        # сложная обработка больших текстов)
        max_text_length = 10000
        if len(text) > max_text_length:
            text = text[:max_text_length]
            logger.info(f"Текст усечен до {max_text_length} символов для пользователя {user_id}")
        
        # Использование LLMService для генерации суммаризации
        llm_service = OllamaService()
        try:
            summary = llm_service.summarize_text(text)
            logger.info(f"Суммаризация текста успешно выполнена для пользователя {user_id}")
            return f"Суммаризация текста:\n\n{summary}"
        except LLMServiceError as e:
            logger.error(f"Ошибка при суммаризации текста для пользователя {user_id}: {str(e)}")
            return "Произошла ошибка при генерации суммаризации. Пожалуйста, попробуйте позже."
            
    except Exception as e:
        logger.error(f"Ошибка при суммаризации текста для пользователя {user_id}: {str(e)}")
        return "Произошла ошибка при обработке вашей команды. Пожалуйста, попробуйте позже."