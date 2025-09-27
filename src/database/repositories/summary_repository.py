"""
Репозиторий для работы с суммаризациями в базе данных.
"""

import logging
import json
from typing import List, Optional
from datetime import datetime
from src.database.models.summary import Summary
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


class SummaryRepository:
    """Класс для работы с суммаризациями в базе данных."""

    def __init__(self, db_connection: Optional[DatabaseConnection] = None):
        """Инициализация репозитория суммаризаций."""
        self.db = db_connection or DatabaseConnection()

    def create(self, summary: Summary) -> Summary:
        """
        Создание новой суммаризации.
        
        Args:
            summary: Объект суммаризации для создания
            
        Returns:
            Summary: Созданный объект суммаризации
            
        Raises:
            EntityCreationError: Если произошла ошибка при создании суммаризации
        """
        try:
            logger.info(f"Создание новой суммаризации для пользователя {summary.user_id}")
            
            # Проверка существования пользователя по telegram_id
            user_check_query = "SELECT id FROM users WHERE telegram_id = %s"
            user_check_params = (summary.user_id,)
            user_result = self.db.execute_single_query(user_check_query, user_check_params)
            
            if user_result is None:
                logger.error(f"Пользователь с Telegram ID {summary.user_id} не существует")
                raise EntityCreationError("Summary", f"Пользователь с Telegram ID {summary.user_id} не существует")
            
            # Проверка существования ссылки (если указана)
            link_user_id = None
            if summary.link_id is not None:
                link_check_query = "SELECT id, user_id FROM links WHERE id = %s"
                link_check_params = (summary.link_id,)
                link_result = self.db.execute_single_query(link_check_query, link_check_params)
                
                if link_result is None:
                    logger.error(f"Ссылка с ID {summary.link_id} не существует")
                    raise EntityCreationError("Summary", f"Ссылка с ID {summary.link_id} не существует")
                
                # Проверяем, что ссылка принадлежит тому же пользователю
                link_user_id = link_result['user_id']
                if link_user_id != user_result['id']:
                    logger.error(f"Ссылка с ID {summary.link_id} не принадлежит пользователю {summary.user_id}")
                    raise EntityCreationError("Summary", f"Ссылка не принадлежит указанному пользователю")
            
            query = """
                INSERT INTO summaries (user_id, link_id, content, summary, content_type, summary_metadata, created_at)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING id
            """
            params = (
                user_result['id'],  # Используем реальный ID пользователя из базы данных
                summary.link_id,
                summary.content,
                summary.summary_text,
                summary.content_type,
                json.dumps(summary.summary_metadata),
                summary.created_at
            )
            
            result = self.db.execute_single_query(query, params)
            if result:
                summary.id = result['id']
            
            logger.info(f"Суммаризация для пользователя {summary.user_id} успешно создана с ID {summary.id}")
            return summary
        except EntityCreationError:
            # Re-raise the specific error
            raise
        except Exception as e:
            logger.error(f"Ошибка при создании суммаризации для пользователя {summary.user_id}: {str(e)}")
            raise EntityCreationError("Summary", str(e))

    def get_by_id(self, summary_id: int) -> Summary:
        """
        Получение суммаризации по ID.
        
        Args:
            summary_id: Идентификатор суммаризации
            
        Returns:
            Summary: Объект суммаризации
            
        Raises:
            EntityNotFoundError: Если суммаризация не найдена
        """
        try:
            logger.info(f"Получение суммаризации по ID: {summary_id}")
            
            query = "SELECT * FROM summaries WHERE id = %s"
            params = (summary_id,)
            
            result = self.db.execute_single_query(query, params)
            if result is None:
                logger.warning(f"Суммаризация с ID {summary_id} не найдена")
                raise EntityNotFoundError("Summary", summary_id)
            
            # Получаем telegram_id пользователя
            user_query = "SELECT telegram_id FROM users WHERE id = %s"
            user_params = (result['user_id'],)
            user_result = self.db.execute_single_query(user_query, user_params)
            telegram_id = user_result['telegram_id'] if user_result else result['user_id']
            
            # Получаем link_id если есть
            link_id = result['link_id']
            
            summary = Summary(
                id=result['id'],
                user_id=telegram_id,  # Возвращаем telegram_id вместо внутреннего ID
                content=result['content'],
                summary_text=result['summary'],
                link_id=link_id,
                content_type=result['content_type'],
                summary_metadata=json.loads(result['summary_metadata']) if result['summary_metadata'] else {},
                created_at=result['created_at']
            )
            
            logger.info(f"Суммаризация с ID {summary_id} успешно получена")
            return summary
        except DatabaseError:
            raise
        except Exception as e:
            logger.error(f"Ошибка при получении суммаризации с ID {summary_id}: {str(e)}")
            raise EntityNotFoundError("Summary", summary_id)

    def get_all(self) -> List[Summary]:
        """
        Получение всех суммаризаций.
        
        Returns:
            List[Summary]: Список всех суммаризаций
            
        Raises:
            DatabaseError: Если произошла ошибка при получении суммаризаций
        """
        try:
            logger.info("Получение всех суммаризаций")
            
            query = """
                SELECT s.*, u.telegram_id 
                FROM summaries s 
                JOIN users u ON s.user_id = u.id
            """
            results = self.db.execute_query(query)
            
            summaries = []
            for result in results:
                summary = Summary(
                    id=result['id'],
                    user_id=result['telegram_id'],  # Возвращаем telegram_id вместо внутреннего ID
                    content=result['content'],
                    summary_text=result['summary'],
                    link_id=result['link_id'],
                    content_type=result['content_type'],
                    summary_metadata=json.loads(result['summary_metadata']) if result['summary_metadata'] else {},
                    created_at=result['created_at']
                )
                summaries.append(summary)
            
            logger.info(f"Успешно получено {len(summaries)} суммаризаций")
            return summaries
        except Exception as e:
            logger.error(f"Ошибка при получении всех суммаризаций: {str(e)}")
            raise DatabaseError(f"Ошибка при получении всех суммаризаций: {str(e)}")

    def update(self, summary: Summary) -> Summary:
        """
        Обновление суммаризации.
        
        Args:
            summary: Объект суммаризации для обновления
            
        Returns:
            Summary: Обновленный объект суммаризации
            
        Raises:
            EntityUpdateError: Если произошла ошибка при обновлении суммаризации
        """
        try:
            if summary.id is None:
                raise EntityUpdateError("Summary", 0, "Summary ID is required for update")
                
            logger.info(f"Обновление суммаризации с ID: {summary.id}")
            
            # Проверка существования пользователя по telegram_id
            user_check_query = "SELECT id FROM users WHERE telegram_id = %s"
            user_check_params = (summary.user_id,)
            user_result = self.db.execute_single_query(user_check_query, user_check_params)
            
            if user_result is None:
                logger.error(f"Пользователь с Telegram ID {summary.user_id} не существует")
                raise EntityUpdateError("Summary", summary.id or 0, f"Пользователь с Telegram ID {summary.user_id} не существует")
            
            # Проверка существования ссылки (если указана)
            link_user_id = None
            if summary.link_id is not None:
                link_check_query = "SELECT id, user_id FROM links WHERE id = %s"
                link_check_params = (summary.link_id,)
                link_result = self.db.execute_single_query(link_check_query, link_check_params)
                
                if link_result is None:
                    logger.error(f"Ссылка с ID {summary.link_id} не существует")
                    raise EntityUpdateError("Summary", summary.id or 0, f"Ссылка с ID {summary.link_id} не существует")
                
                # Проверяем, что ссылка принадлежит тому же пользователю
                link_user_id = link_result['user_id']
                if link_user_id != user_result['id']:
                    logger.error(f"Ссылка с ID {summary.link_id} не принадлежит пользователю {summary.user_id}")
                    raise EntityUpdateError("Summary", summary.id or 0, f"Ссылка не принадлежит указанному пользователю")
            
            query = """
                UPDATE summaries 
                SET user_id = %s, link_id = %s, content = %s, summary = %s, 
                    content_type = %s, summary_metadata = %s
                WHERE id = %s
            """
            params = (
                user_result['id'],  # Используем реальный ID пользователя из базы данных
                summary.link_id,
                summary.content,
                summary.summary_text,
                summary.content_type,
                json.dumps(summary.summary_metadata),
                summary.id
            )
            
            self.db.execute_update(query, params)
            logger.info(f"Суммаризация с ID {summary.id} успешно обновлена")
            return summary
        except EntityUpdateError:
            # Re-raise the specific error
            raise
        except Exception as e:
            summary_id = summary.id or 0
            logger.error(f"Ошибка при обновлении суммаризации с ID {summary_id}: {str(e)}")
            raise EntityUpdateError("Summary", summary_id, str(e))

    def delete(self, summary: Summary) -> None:
        """
        Удаление суммаризации.
        
        Args:
            summary: Объект суммаризации для удаления
            
        Raises:
            EntityDeletionError: Если произошла ошибка при удалении суммаризации
        """
        try:
            if summary.id is None:
                raise EntityDeletionError("Summary", 0, "Summary ID is required for deletion")
                
            logger.info(f"Удаление суммаризации с ID: {summary.id}")
            
            query = "DELETE FROM summaries WHERE id = %s"
            params = (summary.id,)
            
            self.db.execute_update(query, params)
            logger.info(f"Суммаризация с ID {summary.id} успешно удалена")
        except Exception as e:
            summary_id = summary.id or 0
            logger.error(f"Ошибка при удалении суммаризации с ID {summary_id}: {str(e)}")
            raise EntityDeletionError("Summary", summary_id, str(e))

    def delete_by_id(self, summary_id: int) -> None:
        """
        Удаление суммаризации по ID.
        
        Args:
            summary_id: Идентификатор суммаризации для удаления
            
        Raises:
            EntityDeletionError: Если произошла ошибка при удалении суммаризации
        """
        try:
            logger.info(f"Удаление суммаризации по ID: {summary_id}")
            
            query = "DELETE FROM summaries WHERE id = %s"
            params = (summary_id,)
            
            self.db.execute_update(query, params)
            logger.info(f"Суммаризация с ID {summary_id} успешно удалена")
        except Exception as e:
            logger.error(f"Ошибка при удалении суммаризации с ID {summary_id}: {str(e)}")
            raise EntityDeletionError("Summary", summary_id, str(e))