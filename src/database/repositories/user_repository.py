"""
Репозиторий для работы с пользователями в базе данных.
"""

import logging
import json
from typing import List, Optional
from src.database.models.user import User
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


class UserRepository:
    """Класс для работы с пользователями в базе данных."""

    def __init__(self, db_connection: Optional[DatabaseConnection] = None):
        """Инициализация репозитория пользователей."""
        self.db = db_connection or DatabaseConnection()

    def create(self, user: User) -> User:
        """
        Создание нового пользователя.
        
        Args:
            user: Объект пользователя для создания
            
        Returns:
            User: Созданный объект пользователя
            
        Raises:
            EntityCreationError: Если произошла ошибка при создании пользователя
        """
        try:
            logger.info(f"Создание нового пользователя с Telegram ID: {user.telegram_id}")
            
            query = """
                INSERT INTO users (telegram_id, username, first_name, last_name, created_at, last_active, settings)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING id
            """
            params = (
                user.telegram_id,
                user.username,
                user.first_name,
                user.last_name,
                user.created_at,
                user.last_active,
                json.dumps(user.settings)  # Convert dict to JSON string
            )
            
            result = self.db.execute_single_query(query, params)
            if result:
                user.id = result['id']
            
            logger.info(f"Пользователь с Telegram ID {user.telegram_id} успешно создан с ID {user.id}")
            return user
        except Exception as e:
            logger.error(f"Ошибка при создании пользователя с Telegram ID {user.telegram_id}: {str(e)}")
            raise EntityCreationError("User", str(e))

    def get_by_id(self, user_id: int) -> User:
        """
        Получение пользователя по ID.
        
        Args:
            user_id: Идентификатор пользователя
            
        Returns:
            User: Объект пользователя
            
        Raises:
            EntityNotFoundError: Если пользователь не найден
        """
        try:
            logger.info(f"Получение пользователя по ID: {user_id}")
            
            query = "SELECT * FROM users WHERE id = %s"
            params = (user_id,)
            
            result = self.db.execute_single_query(query, params)
            if result is None:
                logger.warning(f"Пользователь с ID {user_id} не найден")
                raise EntityNotFoundError("User", user_id)
            
            user = User(
                id=result['id'],
                telegram_id=result['telegram_id'],
                username=result['username'],
                first_name=result['first_name'],
                last_name=result['last_name'],
                created_at=result['created_at'],
                last_active=result['last_active'],
                settings=result['settings'] if isinstance(result['settings'], dict) else json.loads(result['settings'] or '{}')
            )
            
            logger.info(f"Пользователь с ID {user_id} успешно получен")
            return user
        except DatabaseError:
            raise
        except Exception as e:
            logger.error(f"Ошибка при получении пользователя с ID {user_id}: {str(e)}")
            raise EntityNotFoundError("User", user_id)

    def get_by_telegram_id(self, telegram_id: int) -> User:
        """
        Получение пользователя по Telegram ID.
        
        Args:
            telegram_id: Telegram ID пользователя
            
        Returns:
            User: Объект пользователя
            
        Raises:
            EntityNotFoundError: Если пользователь не найден
        """
        try:
            logger.info(f"Получение пользователя по Telegram ID: {telegram_id}")
            
            query = "SELECT * FROM users WHERE telegram_id = %s"
            params = (telegram_id,)
            
            result = self.db.execute_single_query(query, params)
            if result is None:
                logger.warning(f"Пользователь с Telegram ID {telegram_id} не найден")
                raise EntityNotFoundError("User", telegram_id)
            
            user = User(
                id=result['id'],
                telegram_id=result['telegram_id'],
                username=result['username'],
                first_name=result['first_name'],
                last_name=result['last_name'],
                created_at=result['created_at'],
                last_active=result['last_active'],
                settings=result['settings'] if isinstance(result['settings'], dict) else json.loads(result['settings'] or '{}')
            )
            
            logger.info(f"Пользователь с Telegram ID {telegram_id} успешно получен")
            return user
        except DatabaseError:
            raise
        except Exception as e:
            logger.error(f"Ошибка при получении пользователя с Telegram ID {telegram_id}: {str(e)}")
            raise EntityNotFoundError("User", telegram_id)

    def get_all(self) -> List[User]:
        """
        Получение всех пользователей.
        
        Returns:
            List[User]: Список всех пользователей
            
        Raises:
            DatabaseError: Если произошла ошибка при получении пользователей
        """
        try:
            logger.info("Получение всех пользователей")
            
            query = "SELECT * FROM users"
            results = self.db.execute_query(query)
            
            users = []
            for result in results:
                user = User(
                    id=result['id'],
                    telegram_id=result['telegram_id'],
                    username=result['username'],
                    first_name=result['first_name'],
                    last_name=result['last_name'],
                    created_at=result['created_at'],
                    last_active=result['last_active'],
                    settings=result['settings'] if isinstance(result['settings'], dict) else json.loads(result['settings'] or '{}')
                )
                users.append(user)
            
            logger.info(f"Успешно получено {len(users)} пользователей")
            return users
        except Exception as e:
            logger.error(f"Ошибка при получении всех пользователей: {str(e)}")
            raise DatabaseError(f"Ошибка при получении всех пользователей: {str(e)}")

    def update(self, user: User) -> User:
        """
        Обновление пользователя.
        
        Args:
            user: Объект пользователя для обновления
            
        Returns:
            User: Обновленный объект пользователя
            
        Raises:
            EntityUpdateError: Если произошла ошибка при обновлении пользователя
        """
        try:
            if user.id is None:
                raise EntityUpdateError("User", 0, "User ID is required for update")
                
            logger.info(f"Обновление пользователя с ID: {user.id}")
            
            query = """
                UPDATE users 
                SET telegram_id = %s, username = %s, first_name = %s, last_name = %s, 
                    last_active = %s, settings = %s
                WHERE id = %s
            """
            params = (
                user.telegram_id,
                user.username,
                user.first_name,
                user.last_name,
                user.last_active,
                json.dumps(user.settings),  # Convert dict to JSON string
                user.id
            )
            
            self.db.execute_update(query, params)
            logger.info(f"Пользователь с ID {user.id} успешно обновлен")
            return user
        except Exception as e:
            user_id = user.id or 0
            logger.error(f"Ошибка при обновлении пользователя с ID {user_id}: {str(e)}")
            raise EntityUpdateError("User", user_id, str(e))

    def delete(self, user: User) -> None:
        """
        Удаление пользователя.
        
        Args:
            user: Объект пользователя для удаления
            
        Raises:
            EntityDeletionError: Если произошла ошибка при удалении пользователя
        """
        try:
            if user.id is None:
                raise EntityDeletionError("User", 0, "User ID is required for deletion")
                
            logger.info(f"Удаление пользователя с ID: {user.id}")
            
            query = "DELETE FROM users WHERE id = %s"
            params = (user.id,)
            
            self.db.execute_update(query, params)
            logger.info(f"Пользователь с ID {user.id} успешно удален")
        except Exception as e:
            user_id = user.id or 0
            logger.error(f"Ошибка при удалении пользователя с ID {user_id}: {str(e)}")
            raise EntityDeletionError("User", user_id, str(e))

    def delete_by_id(self, user_id: int) -> None:
        """
        Удаление пользователя по ID.
        
        Args:
            user_id: Идентификатор пользователя для удаления
            
        Raises:
            EntityDeletionError: Если произошла ошибка при удалении пользователя
        """
        try:
            logger.info(f"Удаление пользователя по ID: {user_id}")
            
            query = "DELETE FROM users WHERE id = %s"
            params = (user_id,)
            
            self.db.execute_update(query, params)
            logger.info(f"Пользователь с ID {user_id} успешно удален")
        except Exception as e:
            logger.error(f"Ошибка при удалении пользователя с ID {user_id}: {str(e)}")
            raise EntityDeletionError("User", user_id, str(e))