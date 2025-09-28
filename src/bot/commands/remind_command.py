"""
Обработчик команды /remind.
"""

import logging
from typing import Any

from src.bot.handlers.reminder_handlers import handle_reminder_creation

# Настройка логирования
logger = logging.getLogger(__name__)


async def handle_remind_command(message: Any) -> str:
    """
    Асинхронная функция для обработки команды /remind.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        str: Сообщение о результате создания напоминания
    """
    try:
        logger.info(f"Обработка команды /remind от пользователя {message.from_user.id}")
        
        # Делегируем обработку создания напоминания соответствующему обработчику
        # который использует LLM для извлечения даты и времени
        response_message = await handle_reminder_creation(message)
        
        logger.info(f"Команда /remind успешно обработана для пользователя {message.from_user.id}")
        return response_message
        
    except Exception as e:
        logger.error(f"Ошибка при обработке команды /remind для пользователя {message.from_user.id}: {str(e)}")
        return "Произошла ошибка при обработке вашей команды. Пожалуйста, попробуйте позже."