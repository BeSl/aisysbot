"""
Обработчик команды /remind.
"""

import logging
import re
from typing import Any
from datetime import datetime

from src.services.reminder.reminder_service import ReminderService
from src.database.models.reminder import Reminder
from src.services.exceptions import ReminderServiceError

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
        
        # Извлечение текста команды (без "/remind ")
        command_text = message.text[8:].strip() if message.text.startswith('/remind ') else message.text[7:].strip()
        
        if not command_text:
            logger.warning(f"Пользователь {message.from_user.id} отправил пустую команду /remind")
            return "Пожалуйста, укажите текст напоминания. Пример: /remind Встреча с клиентом завтра в 15:00"
        
        # Простая обработка текста напоминания
        # В реальной реализации здесь может быть более сложный парсинг для извлечения даты и времени
        title = command_text[:255]  # Ограничиваем длину заголовка
        description = command_text if len(command_text) > 255 else None
        
        # Создание объекта напоминания
        user_id = message.from_user.id
        reminder = Reminder(user_id=user_id, title=title, description=description)
        
        # Обработка напоминания через ReminderService
        reminder_service = ReminderService()
        try:
            created_reminder = reminder_service.create_reminder(
                user_id=user_id,
                title=title,
                description=description
            )
            logger.info(f"Новое напоминание создано для пользователя {user_id} с ID {created_reminder.id}")
            response_message = f"Напоминание успешно создано:\n\n{title}"
            if description and description != title:
                response_message += f"\n\n{description}"
        except ReminderServiceError as e:
            logger.error(f"Ошибка при создании напоминания для пользователя {user_id}: {str(e)}")
            response_message = "Произошла ошибка при создании напоминания. Пожалуйста, попробуйте позже."
        
        logger.info(f"Команда /remind успешно обработана для пользователя {message.from_user.id}")
        return response_message
        
    except Exception as e:
        logger.error(f"Ошибка при обработке команды /remind для пользователя {message.from_user.id}: {str(e)}")
        return "Произошла ошибка при обработке вашей команды. Пожалуйста, попробуйте позже."