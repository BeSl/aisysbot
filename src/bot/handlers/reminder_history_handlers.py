"""
Обработчики сообщений для функциональности истории напоминаний.
"""

import logging
import sys
import os
from typing import Any
from datetime import datetime

# Добавляем src в путь для импортов
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from services.reminder.reminder_service import ReminderService
from services.exceptions import ReminderServiceError
from database.exceptions import DatabaseError

# Настройка логирования
logger = logging.getLogger(__name__)

# Инициализация сервиса
reminder_service = ReminderService()


async def handle_reminder_history(message: Any) -> str:
    """
    Обработчик отображения истории напоминаний.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        Строка с результатом операции (история напоминаний)
    """
    try:
        logger.info("Начало обработки запроса истории напоминаний")
        
        # Получение ID пользователя
        user_id = message.from_user.id if hasattr(message, 'from_user') and hasattr(message.from_user, 'id') else 0
        
        # Получение истории напоминаний (будущие и 5 прошедших)
        logger.info(f"Получение истории напоминаний для пользователя {user_id}")
        reminders = reminder_service.get_reminder_history(user_id, limit_future=10, limit_past=5)
        
        if not reminders:
            logger.info(f"Для пользователя {user_id} не найдено напоминаний в истории")
            return "У вас пока нет напоминаний в истории."
        
        # Разделяем будущие и прошедшие напоминания
        current_time = datetime.now()
        future_reminders = [r for r in reminders if r.remind_at and r.remind_at > current_time]
        past_reminders = [r for r in reminders if r.remind_at and r.remind_at <= current_time]
        
        # Формирование списка будущих напоминаний
        future_list = ""
        if future_reminders:
            future_list = "\n".join([
                f"  • {reminder.title} ({reminder.remind_at.strftime('%d.%m.%Y в %H:%M') if reminder.remind_at else 'Без времени'})"
                for reminder in future_reminders
            ])
        
        # Формирование списка прошедших напоминаний
        past_list = ""
        if past_reminders:
            past_list = "\n".join([
                f"  • {reminder.title} ({reminder.remind_at.strftime('%d.%m.%Y в %H:%M') if reminder.remind_at else 'Без времени'})"
                for reminder in past_reminders
            ])
        
        # Формирование ответа
        response_parts = []
        response_parts.append("История ваших напоминаний:")
        
        if future_list:
            response_parts.append(f"\nБудущие напоминания:\n{future_list}")
        else:
            response_parts.append("\nБудущих напоминаний нет")
            
        if past_list:
            response_parts.append(f"\nПрошедшие напоминания:\n{past_list}")
        else:
            response_parts.append("\nПрошедших напоминаний нет")
        
        logger.info(f"Успешно получено {len(reminders)} напоминаний из истории для пользователя {user_id}")
        return "\n".join(response_parts)
        
    except DatabaseError as e:
        logger.error(f"Ошибка при получении истории напоминаний: {str(e)}")
        return f"Ошибка при получении истории напоминаний: {str(e)}"
    except Exception as e:
        logger.error(f"Неожиданная ошибка при получении истории напоминаний: {str(e)}")
        return f"Произошла ошибка при получении истории напоминаний: {str(e)}"