"""
Репозиторий для работы с напоминаниями в базе данных.
"""

import logging
from typing import List, Optional
from datetime import datetime
from src.database.models.reminder import Reminder
from src.database.database import DatabaseConnection
from src.database.exceptions import (
    DatabaseError,
    EntityNotFoundError,
    EntityCreationError,
    EntityUpdateError,
    EntityDeletionError
)

# Настройка логирования
logger = logging.getLogger(__name__)


class ReminderRepository:
    """Класс для работы с напоминаниями в базе данных."""

    def __init__(self, db_connection: Optional[DatabaseConnection] = None):
        """Инициализация репозитория напоминаний."""
        self.db = db_connection or DatabaseConnection()

    def create(self, reminder: Reminder) -> Reminder:
        """
        Создание нового напоминания.
        
        Args:
            reminder: Объект напоминания для создания
            
        Returns:
            Reminder: Созданный объект напоминания
            
        Raises:
            EntityCreationError: Если произошла ошибка при создании напоминания
        """
        try:
            logger.info(f"Создание нового напоминания для пользователя {reminder.user_id}")
            
            # Проверка существования пользователя по telegram_id
            user_check_query = "SELECT id FROM users WHERE telegram_id = %s"
            user_check_params = (reminder.user_id,)
            user_result = self.db.execute_single_query(user_check_query, user_check_params)
            
            if user_result is None:
                logger.error(f"Пользователь с Telegram ID {reminder.user_id} не существует")
                raise EntityCreationError("Reminder", f"Пользователь с Telegram ID {reminder.user_id} не существует")
            
            query = """
                INSERT INTO reminders (user_id, title, description, remind_at, recurrence_pattern, is_active, created_at, updated_at)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING id
            """
            params = (
                user_result['id'],  # Используем реальный ID пользователя из базы данных
                reminder.title,
                reminder.description,
                reminder.remind_at,
                reminder.recurrence_pattern,
                reminder.active,
                reminder.created_at,
                reminder.updated_at
            )
            
            result = self.db.execute_single_query(query, params)
            if result:
                reminder.id = result['id']
            
            logger.info(f"Напоминание для пользователя {reminder.user_id} успешно создано с ID {reminder.id}")
            return reminder
        except EntityCreationError:
            # Re-raise the specific error
            raise
        except Exception as e:
            logger.error(f"Ошибка при создании напоминания для пользователя {reminder.user_id}: {str(e)}")
            raise EntityCreationError("Reminder", str(e))

    def get_by_id(self, reminder_id: int) -> Reminder:
        """
        Получение напоминания по ID.
        
        Args:
            reminder_id: Идентификатор напоминания
            
        Returns:
            Reminder: Объект напоминания
            
        Raises:
            EntityNotFoundError: Если напоминание не найдено
        """
        try:
            logger.info(f"Получение напоминания по ID: {reminder_id}")
            
            query = "SELECT * FROM reminders WHERE id = %s"
            params = (reminder_id,)
            
            result = self.db.execute_single_query(query, params)
            if result is None:
                logger.warning(f"Напоминание с ID {reminder_id} не найдено")
                raise EntityNotFoundError("Reminder", reminder_id)
            
            # Получаем telegram_id пользователя
            user_query = "SELECT telegram_id FROM users WHERE id = %s"
            user_params = (result['user_id'],)
            user_result = self.db.execute_single_query(user_query, user_params)
            telegram_id = user_result['telegram_id'] if user_result else result['user_id']
            
            reminder = Reminder(
                id=result['id'],
                user_id=telegram_id,  # Возвращаем telegram_id вместо внутреннего ID
                title=result['title'],
                description=result['description'],
                remind_at=result['remind_at'],
                recurrence_pattern=result['recurrence_pattern'],
                is_active=result['is_active'],
                created_at=result['created_at'],
                updated_at=result['updated_at']
            )
            
            logger.info(f"Напоминание с ID {reminder_id} успешно получено")
            return reminder
        except DatabaseError:
            raise
        except Exception as e:
            logger.error(f"Ошибка при получении напоминания с ID {reminder_id}: {str(e)}")
            raise EntityNotFoundError("Reminder", reminder_id)

    def get_all(self) -> List[Reminder]:
        """
        Получение всех напоминаний.
        
        Returns:
            List[Reminder]: Список всех напоминаний
            
        Raises:
            DatabaseError: Если произошла ошибка при получении напоминаний
        """
        try:
            logger.info("Получение всех напоминаний")
            
            query = """
                SELECT r.*, u.telegram_id 
                FROM reminders r 
                JOIN users u ON r.user_id = u.id
            """
            results = self.db.execute_query(query)
            
            reminders = []
            for result in results:
                reminder = Reminder(
                    id=result['id'],
                    user_id=result['telegram_id'],  # Возвращаем telegram_id вместо внутреннего ID
                    title=result['title'],
                    description=result['description'],
                    remind_at=result['remind_at'],
                    recurrence_pattern=result['recurrence_pattern'],
                    is_active=result['is_active'],
                    created_at=result['created_at'],
                    updated_at=result['updated_at']
                )
                reminders.append(reminder)
            
            logger.info(f"Успешно получено {len(reminders)} напоминаний")
            return reminders
        except Exception as e:
            logger.error(f"Ошибка при получении всех напоминаний: {str(e)}")
            raise DatabaseError(f"Ошибка при получении всех напоминаний: {str(e)}")

    def get_due_reminders(self, current_time: Optional[datetime] = None) -> List[Reminder]:
        """
        Получение списка напоминаний, которые должны сработать к указанному времени.
        
        Args:
            current_time: Текущее время для проверки (опционально, по умолчанию datetime.now())
            
        Returns:
            List[Reminder]: Список напоминаний, которые должны сработать
        """
        try:
            if current_time is None:
                current_time = datetime.now()
                
            logger.info(f"Получение напоминаний, которые должны сработать к {current_time}")
            
            query = """
                SELECT r.*, u.telegram_id 
                FROM reminders r 
                JOIN users u ON r.user_id = u.id
                WHERE r.is_active = true 
                AND r.remind_at <= %s
            """
            params = (current_time,)
            
            results = self.db.execute_query(query, params)
            
            reminders = []
            for result in results:
                reminder = Reminder(
                    id=result['id'],
                    user_id=result['telegram_id'],  # Возвращаем telegram_id вместо внутреннего ID
                    title=result['title'],
                    description=result['description'],
                    remind_at=result['remind_at'],
                    recurrence_pattern=result['recurrence_pattern'],
                    is_active=result['is_active'],
                    created_at=result['created_at'],
                    updated_at=result['updated_at']
                )
                reminders.append(reminder)
            
            logger.info(f"Успешно получено {len(reminders)} напоминаний, которые должны сработать")
            return reminders
        except Exception as e:
            logger.error(f"Ошибка при получении напоминаний, которые должны сработать: {str(e)}")
            raise DatabaseError(f"Ошибка при получении напоминаний: {str(e)}")

    def update(self, reminder: Reminder) -> Reminder:
        """
        Обновление напоминания.
        
        Args:
            reminder: Объект напоминания для обновления
            
        Returns:
            Reminder: Обновленный объект напоминания
            
        Raises:
            EntityUpdateError: Если произошла ошибка при обновлении напоминания
        """
        try:
            if reminder.id is None:
                raise EntityUpdateError("Reminder", 0, "Reminder ID is required for update")
                
            logger.info(f"Обновление напоминания с ID: {reminder.id}")
            
            # Проверка существования пользователя по telegram_id
            user_check_query = "SELECT id FROM users WHERE telegram_id = %s"
            user_check_params = (reminder.user_id,)
            user_result = self.db.execute_single_query(user_check_query, user_check_params)
            
            if user_result is None:
                logger.error(f"Пользователь с Telegram ID {reminder.user_id} не существует")
                raise EntityUpdateError("Reminder", reminder.id or 0, f"Пользователь с Telegram ID {reminder.user_id} не существует")
            
            query = """
                UPDATE reminders 
                SET user_id = %s, title = %s, description = %s, remind_at = %s, 
                    recurrence_pattern = %s, is_active = %s, updated_at = %s
                WHERE id = %s
            """
            params = (
                user_result['id'],  # Используем реальный ID пользователя из базы данных
                reminder.title,
                reminder.description,
                reminder.remind_at,
                reminder.recurrence_pattern,
                reminder.active,
                reminder.updated_at or datetime.now(),
                reminder.id
            )
            
            self.db.execute_update(query, params)
            logger.info(f"Напоминание с ID {reminder.id} успешно обновлено")
            return reminder
        except EntityUpdateError:
            # Re-raise the specific error
            raise
        except Exception as e:
            reminder_id = reminder.id or 0
            logger.error(f"Ошибка при обновлении напоминания с ID {reminder_id}: {str(e)}")
            raise EntityUpdateError("Reminder", reminder_id, str(e))

    def delete(self, reminder: Reminder) -> None:
        """
        Удаление напоминания.
        
        Args:
            reminder: Объект напоминания для удаления
            
        Raises:
            EntityDeletionError: Если произошла ошибка при удалении напоминания
        """
        try:
            if reminder.id is None:
                raise EntityDeletionError("Reminder", 0, "Reminder ID is required for deletion")
                
            logger.info(f"Удаление напоминания с ID: {reminder.id}")
            
            query = "DELETE FROM reminders WHERE id = %s"
            params = (reminder.id,)
            
            self.db.execute_update(query, params)
            logger.info(f"Напоминание с ID {reminder.id} успешно удалено")
        except Exception as e:
            reminder_id = reminder.id or 0
            logger.error(f"Ошибка при удалении напоминания с ID {reminder_id}: {str(e)}")
            raise EntityDeletionError("Reminder", reminder_id, str(e))

    def delete_by_id(self, reminder_id: int) -> None:
        """
        Удаление напоминания по ID.
        
        Args:
            reminder_id: Идентификатор напоминания для удаления
            
        Raises:
            EntityDeletionError: Если произошла ошибка при удалении напоминания
        """
        try:
            logger.info(f"Удаление напоминания по ID: {reminder_id}")
            
            query = "DELETE FROM reminders WHERE id = %s"
            params = (reminder_id,)
            
            self.db.execute_update(query, params)
            logger.info(f"Напоминание с ID {reminder_id} успешно удалено")
        except Exception as e:
            logger.error(f"Ошибка при удалении напоминания с ID {reminder_id}: {str(e)}")
            raise EntityDeletionError("Reminder", reminder_id, str(e))

    def get_reminder_history(self, user_id: int, limit_future: int = 10, limit_past: int = 5) -> List[Reminder]:
        """
        Получение истории напоминаний для пользователя.
        
        Args:
            user_id: Идентификатор пользователя (telegram_id)
            limit_future: Количество будущих напоминаний для отображения
            limit_past: Количество прошедших напоминаний для отображения
            
        Returns:
            List[Reminder]: Список напоминаний, отсортированных по времени
        """
        try:
            logger.info(f"Получение истории напоминаний для пользователя {user_id}")
            
            # Получаем внутренний ID пользователя по telegram_id
            user_check_query = "SELECT id FROM users WHERE telegram_id = %s"
            user_check_params = (user_id,)
            user_result = self.db.execute_single_query(user_check_query, user_check_params)
            
            if user_result is None:
                logger.warning(f"Пользователь с Telegram ID {user_id} не найден")
                return []
            
            user_internal_id = user_result['id']
            
            # Получаем будущие напоминания (активные, с датой в будущем)
            future_query = """
                SELECT r.*, u.telegram_id 
                FROM reminders r 
                JOIN users u ON r.user_id = u.id
                WHERE r.user_id = %s AND r.is_active = true AND r.remind_at > NOW()
                ORDER BY r.remind_at ASC
                LIMIT %s
            """
            future_params = (user_internal_id, limit_future)
            future_results = self.db.execute_query(future_query, future_params)
            
            # Получаем прошедшие напоминания (активные, с датой в прошлом)
            past_query = """
                SELECT r.*, u.telegram_id 
                FROM reminders r 
                JOIN users u ON r.user_id = u.id
                WHERE r.user_id = %s AND r.is_active = true AND r.remind_at <= NOW()
                ORDER BY r.remind_at DESC
                LIMIT %s
            """
            past_params = (user_internal_id, limit_past)
            past_results = self.db.execute_query(past_query, past_params)
            
            # Комбинируем результаты
            all_results = future_results + past_results
            
            reminders = []
            for result in all_results:
                reminder = Reminder(
                    id=result['id'],
                    user_id=result['telegram_id'],  # Возвращаем telegram_id вместо внутреннего ID
                    title=result['title'],
                    description=result['description'],
                    remind_at=result['remind_at'],
                    recurrence_pattern=result['recurrence_pattern'],
                    is_active=result['is_active'],
                    created_at=result['created_at'],
                    updated_at=result['updated_at']
                )
                reminders.append(reminder)
            
            logger.info(f"Успешно получено {len(reminders)} напоминаний из истории для пользователя {user_id}")
            return reminders
        except Exception as e:
            logger.error(f"Ошибка при получении истории напоминаний для пользователя {user_id}: {str(e)}")
            raise DatabaseError(f"Ошибка при получении истории напоминаний: {str(e)}")
