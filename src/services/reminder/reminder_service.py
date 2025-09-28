"""
Сервис для управления напоминаниями.
"""

import logging
from typing import List, Optional
from datetime import datetime

from src.database.repositories.reminder_repository import ReminderRepository
from src.database.models.reminder import Reminder
from src.services.exceptions import ReminderServiceError

# Настройка логирования
logger = logging.getLogger(__name__)


class ReminderService:
    """Класс для работы с напоминаниями."""

    def __init__(self, reminder_repository: Optional[ReminderRepository] = None):
        """
        Инициализация сервиса напоминаний.
        
        Args:
            reminder_repository: Репозиторий для работы с напоминаниями (опционально)
        """
        self.reminder_repository = reminder_repository or ReminderRepository()
        logger.info("Инициализирован ReminderService")

    def create_reminder(self, user_id: int, title: str, description: Optional[str] = None, 
                       remind_at: Optional[datetime] = None) -> Reminder:
        """
        Создание нового напоминания.
        
        Args:
            user_id: Идентификатор пользователя
            title: Заголовок напоминания
            description: Описание напоминания (опционально)
            remind_at: Время срабатывания напоминания (опционально)
            
        Returns:
            Созданный объект напоминания
            
        Raises:
            ReminderServiceError: При ошибках создания напоминания
        """
        try:
            logger.info(f"Создание нового напоминания для пользователя {user_id}")
            
            reminder = Reminder(user_id, title, description, remind_at)
            created_reminder = self.reminder_repository.create(reminder)
            
            logger.info(f"Напоминание для пользователя {user_id} успешно создано с ID {created_reminder.id}")
            return created_reminder
        except Exception as e:
            logger.error(f"Ошибка при создании напоминания для пользователя {user_id}: {str(e)}")
            raise ReminderServiceError(f"Ошибка при создании напоминания: {str(e)}", e)

    def get_reminder_by_id(self, reminder_id: int) -> Reminder:
        """
        Получение напоминания по ID.
        
        Args:
            reminder_id: Идентификатор напоминания
            
        Returns:
            Объект напоминания
            
        Raises:
            ReminderServiceError: При ошибках получения напоминания
        """
        try:
            logger.info(f"Получение напоминания по ID: {reminder_id}")
            reminder = self.reminder_repository.get_by_id(reminder_id)
            logger.info(f"Напоминание с ID {reminder_id} успешно получено")
            return reminder
        except Exception as e:
            logger.error(f"Ошибка при получении напоминания с ID {reminder_id}: {str(e)}")
            raise ReminderServiceError(f"Ошибка при получении напоминания: {str(e)}", e)

    def get_all_reminders(self) -> List[Reminder]:
        """
        Получение всех напоминаний.
        
        Returns:
            Список всех напоминаний
            
        Raises:
            ReminderServiceError: При ошибках получения напоминаний
        """
        try:
            logger.info("Получение всех напоминаний")
            reminders = self.reminder_repository.get_all()
            logger.info(f"Успешно получено {len(reminders)} напоминаний")
            return reminders
        except Exception as e:
            logger.error(f"Ошибка при получении всех напоминаний: {str(e)}")
            raise ReminderServiceError(f"Ошибка при получении всех напоминаний: {str(e)}", e)

    def update_reminder(self, reminder: Reminder) -> Reminder:
        """
        Обновление напоминания.
        
        Args:
            reminder: Объект напоминания для обновления
            
        Returns:
            Обновленный объект напоминания
            
        Raises:
            ReminderServiceError: При ошибках обновления напоминания
        """
        try:
            logger.info(f"Обновление напоминания с ID: {reminder.id}")
            updated_reminder = self.reminder_repository.update(reminder)
            logger.info(f"Напоминание с ID {reminder.id} успешно обновлено")
            return updated_reminder
        except Exception as e:
            logger.error(f"Ошибка при обновлении напоминания с ID {reminder.id}: {str(e)}")
            raise ReminderServiceError(f"Ошибка при обновлении напоминания: {str(e)}", e)

    def delete_reminder(self, reminder: Reminder) -> None:
        """
        Удаление напоминания.
        
        Args:
            reminder: Объект напоминания для удаления
            
        Raises:
            ReminderServiceError: При ошибках удаления напоминания
        """
        try:
            logger.info(f"Удаление напоминания с ID: {reminder.id}")
            self.reminder_repository.delete(reminder)
            logger.info(f"Напоминание с ID {reminder.id} успешно удалено")
        except Exception as e:
            logger.error(f"Ошибка при удалении напоминания с ID {reminder.id}: {str(e)}")
            raise ReminderServiceError(f"Ошибка при удалении напоминания: {str(e)}", e)

    def delete_reminder_by_id(self, reminder_id: int) -> None:
        """
        Удаление напоминания по ID.
        
        Args:
            reminder_id: Идентификатор напоминания для удаления
            
        Raises:
            ReminderServiceError: При ошибках удаления напоминания
        """
        try:
            logger.info(f"Удаление напоминания по ID: {reminder_id}")
            self.reminder_repository.delete_by_id(reminder_id)
            logger.info(f"Напоминание с ID {reminder_id} успешно удалено")
        except Exception as e:
            logger.error(f"Ошибка при удалении напоминания с ID {reminder_id}: {str(e)}")
            raise ReminderServiceError(f"Ошибка при удалении напоминания: {str(e)}", e)

    def get_due_reminders(self, current_time: Optional[datetime] = None) -> List[Reminder]:
        """
        Получение списка напоминаний, которые должны сработать к указанному времени.
        
        Args:
            current_time: Текущее время для проверки (опционально, по умолчанию datetime.now())
            
        Returns:
            Список напоминаний, которые должны сработать
            
        Note:
            Этот метод требует реализации логики фильтрации напоминаний по времени в репозитории.
            В текущей реализации ReminderRepository такой функционал отсутствует.
        """
        # Заглушка, так как в текущем ReminderRepository нет метода для получения 
        # напоминаний по времени
        logger.warning("Метод get_due_reminders не реализован в ReminderRepository")
        return []

    def send_reminder_notification(self, reminder: Reminder) -> None:
        """
        Отправка уведомления о напоминании.
        
        Args:
            reminder: Напоминание для отправки уведомления
            
        Note:
            Этот метод требует интеграции с системой отправки уведомлений (например, Telegram ботом).
            В текущей реализации это заглушка.
        """
        # Заглушка для отправки уведомления
        logger.info(f"Отправка уведомления о напоминании для пользователя {reminder.user_id}: {reminder.title}")
        # Здесь должна быть логика отправки уведомления через Telegram бота или другой канал

    def get_reminder_history(self, user_id: int, limit_future: int = 10, limit_past: int = 5) -> List[Reminder]:
        """
        Получение истории напоминаний для пользователя.
        
        Args:
            user_id: Идентификатор пользователя (telegram_id)
            limit_future: Количество будущих напоминаний для отображения
            limit_past: Количество прошедших напоминаний для отображения
            
        Returns:
            Список напоминаний
            
        Raises:
            ReminderServiceError: При ошибках получения истории напоминаний
        """
        try:
            logger.info(f"Получение истории напоминаний для пользователя {user_id}")
            reminders = self.reminder_repository.get_reminder_history(user_id, limit_future, limit_past)
            logger.info(f"Успешно получено {len(reminders)} напоминаний из истории для пользователя {user_id}")
            return reminders
        except Exception as e:
            logger.error(f"Ошибка при получении истории напоминаний для пользователя {user_id}: {str(e)}")
            raise ReminderServiceError(f"Ошибка при получении истории напоминаний: {str(e)}", e)
