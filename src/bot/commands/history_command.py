"""
Обработчик команды /history для отображения истории напоминаний.
"""

import logging
import sys
import os
from typing import Any

# Добавляем src в путь для импортов
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from bot.handlers.reminder_history_handlers import handle_reminder_history

# Настройка логирования
logger = logging.getLogger(__name__)


async def handle_history_command(message: Any) -> str:
    """
    Асинхронная функция для обработки команды /history.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        str: Сообщение с историей напоминаний пользователя
    """
    try:
        logger.info(f"Обработка команды /history от пользователя {message.from_user.id}")
        
        # Делегируем обработку истории напоминаний соответствующему обработчику
        response_message = await handle_reminder_history(message)
        
        logger.info(f"Команда /history успешно обработана для пользователя {message.from_user.id}")
        return response_message
        
    except Exception as e:
        logger.error(f"Ошибка при обработке команды /history для пользователя {message.from_user.id}: {str(e)}")
        return "Произошла ошибка при обработке вашей команды. Пожалуйста, попробуйте позже."