"""
Репозиторий для работы со ссылками в базе данных.
"""

import logging
import json
from typing import List, Optional
from datetime import datetime
from src.database.models.link import Link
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


class LinkRepository:
    """Класс для работы со ссылками в базе данных."""

    def __init__(self, db_connection: Optional[DatabaseConnection] = None):
        """Инициализация репозитория ссылок."""
        self.db = db_connection or DatabaseConnection()

    def create(self, link: Link) -> Link:
        """
        Создание новой ссылки.
        
        Args:
            link: Объект ссылки для создания
            
        Returns:
            Link: Созданный объект ссылки
            
        Raises:
            EntityCreationError: Если произошла ошибка при создании ссылки
        """
        try:
            logger.info(f"Создание новой ссылки для пользователя {link.user_id}")
            
            # Проверка существования пользователя по telegram_id
            user_check_query = "SELECT id FROM users WHERE telegram_id = %s"
            user_check_params = (link.user_id,)
            user_result = self.db.execute_single_query(user_check_query, user_check_params)
            
            if user_result is None:
                logger.error(f"Пользователь с Telegram ID {link.user_id} не существует")
                raise EntityCreationError("Link", f"Пользователь с Telegram ID {link.user_id} не существует")
            
            query = """
                INSERT INTO links (user_id, url, title, description, tags, metadata, created_at, updated_at)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING id
            """
            params = (
                user_result['id'],  # Используем реальный ID пользователя из базы данных
                link.url,
                link.title,
                link.description,
                json.dumps(link.tags),
                json.dumps(link.metadata),
                link.created_at,
                link.updated_at
            )
            
            result = self.db.execute_single_query(query, params)
            if result:
                link.id = result['id']
            
            logger.info(f"Ссылка для пользователя {link.user_id} успешно создана с ID {link.id}")
            return link
        except EntityCreationError:
            # Re-raise the specific error
            raise
        except Exception as e:
            logger.error(f"Ошибка при создании ссылки для пользователя {link.user_id}: {str(e)}")
            raise EntityCreationError("Link", str(e))

    def get_by_id(self, link_id: int) -> Link:
        """
        Получение ссылки по ID.
        
        Args:
            link_id: Идентификатор ссылки
            
        Returns:
            Link: Объект ссылки
            
        Raises:
            EntityNotFoundError: Если ссылка не найдена
        """
        try:
            logger.info(f"Получение ссылки по ID: {link_id}")
            
            query = "SELECT * FROM links WHERE id = %s"
            params = (link_id,)
            
            result = self.db.execute_single_query(query, params)
            if result is None:
                logger.warning(f"Ссылка с ID {link_id} не найдена")
                raise EntityNotFoundError("Link", link_id)
            
            # Получаем telegram_id пользователя
            user_query = "SELECT telegram_id FROM users WHERE id = %s"
            user_params = (result['user_id'],)
            user_result = self.db.execute_single_query(user_query, user_params)
            telegram_id = user_result['telegram_id'] if user_result else result['user_id']
            
            link = Link(
                id=result['id'],
                user_id=telegram_id,  # Возвращаем telegram_id вместо внутреннего ID
                url=result['url'],
                title=result['title'],
                description=result['description'],
                tags=json.loads(result['tags']) if result['tags'] else {},
                metadata=json.loads(result['metadata']) if result['metadata'] else {},
                created_at=result['created_at'],
                updated_at=result['updated_at']
            )
            
            logger.info(f"Ссылка с ID {link_id} успешно получена")
            return link
        except DatabaseError:
            raise
        except Exception as e:
            logger.error(f"Ошибка при получении ссылки с ID {link_id}: {str(e)}")
            raise EntityNotFoundError("Link", link_id)

    def get_all(self) -> List[Link]:
        """
        Получение всех ссылок.
        
        Returns:
            List[Link]: Список всех ссылок
            
        Raises:
            DatabaseError: Если произошла ошибка при получении ссылок
        """
        try:
            logger.info("Получение всех ссылок")
            
            query = """
                SELECT l.*, u.telegram_id 
                FROM links l 
                JOIN users u ON l.user_id = u.id
            """
            results = self.db.execute_query(query)
            
            links = []
            for result in results:
                link = Link(
                    id=result['id'],
                    user_id=result['telegram_id'],  # Возвращаем telegram_id вместо внутреннего ID
                    url=result['url'],
                    title=result['title'],
                    description=result['description'],
                    tags=json.loads(result['tags']) if result['tags'] else {},
                    metadata=json.loads(result['metadata']) if result['metadata'] else {},
                    created_at=result['created_at'],
                    updated_at=result['updated_at']
                )
                links.append(link)
            
            logger.info(f"Успешно получено {len(links)} ссылок")
            return links
        except Exception as e:
            logger.error(f"Ошибка при получении всех ссылок: {str(e)}")
            raise DatabaseError(f"Ошибка при получении всех ссылок: {str(e)}")

    def update(self, link: Link) -> Link:
        """
        Обновление ссылки.
        
        Args:
            link: Объект ссылки для обновления
            
        Returns:
            Link: Обновленный объект ссылки
            
        Raises:
            EntityUpdateError: Если произошла ошибка при обновлении ссылки
        """
        try:
            if link.id is None:
                raise EntityUpdateError("Link", 0, "Link ID is required for update")
                
            logger.info(f"Обновление ссылки с ID: {link.id}")
            
            # Проверка существования пользователя по telegram_id
            user_check_query = "SELECT id FROM users WHERE telegram_id = %s"
            user_check_params = (link.user_id,)
            user_result = self.db.execute_single_query(user_check_query, user_check_params)
            
            if user_result is None:
                logger.error(f"Пользователь с Telegram ID {link.user_id} не существует")
                raise EntityUpdateError("Link", link.id or 0, f"Пользователь с Telegram ID {link.user_id} не существует")
            
            query = """
                UPDATE links 
                SET user_id = %s, url = %s, title = %s, description = %s, 
                    tags = %s, metadata = %s, updated_at = %s
                WHERE id = %s
            """
            params = (
                user_result['id'],  # Используем реальный ID пользователя из базы данных
                link.url,
                link.title,
                link.description,
                json.dumps(link.tags),
                json.dumps(link.metadata),
                link.updated_at or datetime.now(),
                link.id
            )
            
            self.db.execute_update(query, params)
            logger.info(f"Ссылка с ID {link.id} успешно обновлена")
            return link
        except EntityUpdateError:
            # Re-raise the specific error
            raise
        except Exception as e:
            link_id = link.id or 0
            logger.error(f"Ошибка при обновлении ссылки с ID {link_id}: {str(e)}")
            raise EntityUpdateError("Link", link_id, str(e))

    def delete(self, link: Link) -> None:
        """
        Удаление ссылки.
        
        Args:
            link: Объект ссылки для удаления
            
        Raises:
            EntityDeletionError: Если произошла ошибка при удалении ссылки
        """
        try:
            if link.id is None:
                raise EntityDeletionError("Link", 0, "Link ID is required for deletion")
                
            logger.info(f"Удаление ссылки с ID: {link.id}")
            
            query = "DELETE FROM links WHERE id = %s"
            params = (link.id,)
            
            self.db.execute_update(query, params)
            logger.info(f"Ссылка с ID {link.id} успешно удалена")
        except Exception as e:
            link_id = link.id or 0
            logger.error(f"Ошибка при удалении ссылки с ID {link_id}: {str(e)}")
            raise EntityDeletionError("Link", link_id, str(e))

    def delete_by_id(self, link_id: int) -> None:
        """
        Удаление ссылки по ID.
        
        Args:
            link_id: Идентификатор ссылки для удаления
            
        Raises:
            EntityDeletionError: Если произошла ошибка при удалении ссылки
        """
        try:
            logger.info(f"Удаление ссылки по ID: {link_id}")
            
            query = "DELETE FROM links WHERE id = %s"
            params = (link_id,)
            
            self.db.execute_update(query, params)
            logger.info(f"Ссылка с ID {link_id} успешно удалена")
        except Exception as e:
            logger.error(f"Ошибка при удалении ссылки с ID {link_id}: {str(e)}")
            raise EntityDeletionError("Link", link_id, str(e))