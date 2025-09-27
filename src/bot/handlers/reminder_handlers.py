"""
Обработчики сообщений для функциональности напоминаний.
"""

import logging
import re
from typing import Any
from datetime import datetime

from src.services.reminder.reminder_service import ReminderService
from src.services.llm.ollama_service import OllamaService
from src.models.reminder import Reminder as ReminderModel
from src.services.exceptions import ReminderServiceError, LLMServiceError
from src.database.exceptions import (
    DatabaseError,
    EntityCreationError,
    EntityNotFoundError,
    EntityDeletionError
)

# Настройка логирования
logger = logging.getLogger(__name__)

# Инициализация сервисов
reminder_service = ReminderService()
llm_service = OllamaService()


async def handle_reminder_creation(message: Any) -> str:
    """
    Обработчик создания напоминания.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        Строка с результатом операции
    """
    try:
        logger.info("Начало обработки создания напоминания")
        
        # Извлечение текста сообщения
        text = message.text.strip() if hasattr(message, 'text') else ""
        
        if not text:
            logger.warning("Пустое сообщение для создания напоминания")
            return "Пожалуйста, укажите текст напоминания."
        
        # Получение ID пользователя
        user_id = message.from_user.id if hasattr(message, 'from_user') and hasattr(message.from_user, 'id') else 0
        
        # Использование LLM для извлечения времени и даты из сообщения
        logger.info("Использование LLM для извлечения времени и даты из сообщения")
        llm_prompt = f"Из следующего сообщения пользователя извлеки время и дату напоминания в формате ISO 8601. Если время и дата не указаны, верни 'не указано'. Сообщение: '{text}'"
        llm_response = llm_service.generate_text(llm_prompt)
        
        # Попытка парсинга даты и времени из ответа LLM
        remind_at = None
        if llm_response and llm_response.lower() != 'не указано':
            # Простая попытка извлечь дату из ответа LLM
            # В реальной реализации может потребоваться более сложный парсинг
            date_match = re.search(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}', llm_response)
            if date_match:
                try:
                    remind_at = datetime.fromisoformat(date_match.group())
                except ValueError:
                    logger.warning(f"Не удалось распарсить дату из ответа LLM: {llm_response}")
        
        # Создание напоминания
        logger.info(f"Создание напоминания для пользователя {user_id}")
        reminder = reminder_service.create_reminder(
            user_id=user_id,
            title=text[:50] + "..." if len(text) > 50 else text,  # Заголовок - первые 50 символов текста
            description=text,
            remind_at=remind_at
        )
        
        logger.info(f"Напоминание успешно создано с ID {reminder.id}")
        if remind_at:
            return f"Напоминание '{reminder.title}' создано. Напомню {remind_at.strftime('%d.%m.%Y в %H:%M')}."
        else:
            return f"Напоминание '{reminder.title}' создано без указанного времени."
        
    except LLMServiceError as e:
        logger.error(f"Ошибка при использовании LLM сервиса: {str(e)}")
        return f"Ошибка при обработке сообщения: {str(e)}"
    except EntityCreationError as e:
        logger.error(f"Ошибка при создании напоминания в базе данных: {str(e)}")
        return f"Ошибка при создании напоминания: {str(e)}"
    except Exception as e:
        logger.error(f"Неожиданная ошибка при создании напоминания: {str(e)}")
        return f"Произошла ошибка при создании напоминания: {str(e)}"


async def handle_reminder_deletion(message: Any) -> str:
    """
    Обработчик удаления напоминания.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        Строка с результатом операции
    """
    try:
        logger.info("Начало обработки удаления напоминания")
        
        # Извлечение ID напоминания из сообщения
        # Предполагаем, что сообщение содержит ID напоминания
        text = message.text.strip() if hasattr(message, 'text') else ""
        
        if not text or not text.isdigit():
            logger.warning("Некорректный ID напоминания для удаления")
            return "Пожалуйста, укажите корректный ID напоминания для удаления."
        
        reminder_id = int(text)
        
        # Получение ID пользователя
        user_id = message.from_user.id if hasattr(message, 'from_user') and hasattr(message.from_user, 'id') else 0
        
        # Получение напоминания по ID
        logger.info(f"Получение напоминания с ID {reminder_id} для удаления")
        reminder = reminder_service.get_reminder_by_id(reminder_id)
        
        # Проверка, что напоминание принадлежит пользователю
        if reminder.user_id != user_id:
            logger.warning(f"Пользователь {user_id} пытается удалить чужое напоминание {reminder_id}")
            return "Вы не можете удалить это напоминание."
        
        # Удаление напоминания
        logger.info(f"Удаление напоминания с ID {reminder_id}")
        reminder_service.delete_reminder(reminder)
        
        logger.info(f"Напоминание с ID {reminder_id} успешно удалено")
        return f"Напоминание '{reminder.title}' успешно удалено."
        
    except EntityNotFoundError as e:
        logger.error(f"Напоминание не найдено: {str(e)}")
        return "Напоминание с указанным ID не найдено."
    except EntityDeletionError as e:
        logger.error(f"Ошибка при удалении напоминания: {str(e)}")
        return f"Ошибка при удалении напоминания: {str(e)}"
    except Exception as e:
        logger.error(f"Неожиданная ошибка при удалении напоминания: {str(e)}")
        return f"Произошла ошибка при удалении напоминания: {str(e)}"


async def handle_reminder_list(message: Any) -> str:
    """
    Обработчик отображения списка напоминаний.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        Строка с результатом операции (список напоминаний)
    """
    try:
        logger.info("Начало обработки запроса списка напоминаний")
        
        # Получение ID пользователя
        user_id = message.from_user.id if hasattr(message, 'from_user') and hasattr(message.from_user, 'id') else 0
        
        # Получение всех напоминаний
        logger.info(f"Получение списка всех напоминаний")
        all_reminders = reminder_service.get_all_reminders()
        
        # Фильтрация напоминаний по пользователю
        user_reminders = [reminder for reminder in all_reminders if reminder.user_id == user_id]
        
        if not user_reminders:
            logger.info(f"Для пользователя {user_id} не найдено напоминаний")
            return "У вас пока нет напоминаний."
        
        # Формирование списка напоминаний
        reminders_list = "\n".join([
            f"{i+1}. {reminder.title} ({reminder.remind_at.strftime('%d.%m.%Y %H:%M') if reminder.remind_at else 'Без времени'})"
            for i, reminder in enumerate(user_reminders)
        ])
        
        logger.info(f"Успешно получено {len(user_reminders)} напоминаний для пользователя {user_id}")
        return f"Ваши напоминания:\n{reminders_list}"
        
    except DatabaseError as e:
        logger.error(f"Ошибка при получении списка напоминаний: {str(e)}")
        return f"Ошибка при получении списка напоминаний: {str(e)}"
    except Exception as e:
        logger.error(f"Неожиданная ошибка при получении списка напоминаний: {str(e)}")
        return f"Произошла ошибка при получении списка напоминаний: {str(e)}"