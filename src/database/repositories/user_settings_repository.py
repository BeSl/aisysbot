"""
Репозиторий для работы с пользовательскими настройками в базе данных.
"""

import logging
from typing import List, Optional
from datetime import datetime
from src.database.models.user_settings import UserSettings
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


class UserSettingsRepository:
    """Класс для работы с пользовательскими настройками в базе данных."""

    def __init__(self, db_connection: Optional[DatabaseConnection] = None):
        """Инициализация репозитория пользовательских настроек."""
        self.db = db_connection or DatabaseConnection()

    def create(self, user_settings: UserSettings) -> UserSettings:
        """
        Создание новых пользовательских настроек.
        
        Args:
            user_settings: Объект пользовательских настроек для создания
            
        Returns:
            UserSettings: Созданный объект пользовательских настроек
            
        Raises:
            EntityCreationError: Если произошла ошибка при создании настроек
        """
        try:
            logger.info(f"Создание новых настроек для пользователя {user_settings.user_id}")
            
            query = """
                INSERT INTO user_settings (user_id, setting_key, setting_value, updated_at)
                VALUES (%s, %s, %s, %s)
                RETURNING id
            """
            params = (
                user_settings.user_id,
                user_settings.setting_key,
                user_settings.setting_value,
                user_settings.updated_at
            )
            
            result = self.db.execute_single_query(query, params)
            if result:
                user_settings.id = result['id']
            
            logger.info(f"Настройки для пользователя {user_settings.user_id} успешно созданы с ID {user_settings.id}")
            return user_settings
        except Exception as e:
            logger.error(f"Ошибка при создании настроек для пользователя {user_settings.user_id}: {str(e)}")
            raise EntityCreationError("UserSettings", str(e))

    def get_by_id(self, settings_id: int) -> UserSettings:
        """
        Получение настроек по ID.
        
        Args:
            settings_id: Идентификатор настроек
            
        Returns:
            UserSettings: Объект пользовательских настроек
            
        Raises:
            EntityNotFoundError: Если настройки не найдены
        """
        try:
            logger.info(f"Получение настроек по ID: {settings_id}")
            
            query = "SELECT * FROM user_settings WHERE id = %s"
            params = (settings_id,)
            
            result = self.db.execute_single_query(query, params)
            if result is None:
                logger.warning(f"Настройки с ID {settings_id} не найдены")
                raise EntityNotFoundError("UserSettings", settings_id)
            
            user_settings = UserSettings(
                id=result['id'],
                user_id=result['user_id'],
                setting_key=result['setting_key'],
                setting_value=result['setting_value'],
                updated_at=result['updated_at']
            )
            
            logger.info(f"Настройки с ID {settings_id} успешно получены")
            return user_settings
        except DatabaseError:
            raise
        except Exception as e:
            logger.error(f"Ошибка при получении настроек с ID {settings_id}: {str(e)}")
            raise EntityNotFoundError("UserSettings", settings_id)

    def get_by_user_and_key(self, user_id: int, setting_key: str) -> Optional[UserSettings]:
        """
        Получение настроек по пользователю и ключу.
        
        Args:
            user_id: Идентификатор пользователя
            setting_key: Ключ настройки
            
        Returns:
            UserSettings: Объект пользовательских настроек или None, если не найдены
        """
        try:
            logger.info(f"Получение настроек для пользователя {user_id} с ключом {setting_key}")
            
            query = "SELECT * FROM user_settings WHERE user_id = %s AND setting_key = %s"
            params = (user_id, setting_key)
            
            result = self.db.execute_single_query(query, params)
            if result is None:
                logger.info(f"Настройки для пользователя {user_id} с ключом {setting_key} не найдены")
                return None
            
            user_settings = UserSettings(
                id=result['id'],
                user_id=result['user_id'],
                setting_key=result['setting_key'],
                setting_value=result['setting_value'],
                updated_at=result['updated_at']
            )
            
            logger.info(f"Настройки для пользователя {user_id} с ключом {setting_key} успешно получены")
            return user_settings
        except Exception as e:
            logger.error(f"Ошибка при получении настроек для пользователя {user_id} с ключом {setting_key}: {str(e)}")
            return None

    def get_all(self) -> List[UserSettings]:
        """
        Получение всех пользовательских настроек.
        
        Returns:
            List[UserSettings]: Список всех пользовательских настроек
            
        Raises:
            DatabaseError: Если произошла ошибка при получении настроек
        """
        try:
            logger.info("Получение всех пользовательских настроек")
            
            query = "SELECT * FROM user_settings"
            results = self.db.execute_query(query)
            
            user_settings_list = []
            for result in results:
                user_settings = UserSettings(
                    id=result['id'],
                    user_id=result['user_id'],
                    setting_key=result['setting_key'],
                    setting_value=result['setting_value'],
                    updated_at=result['updated_at']
                )
                user_settings_list.append(user_settings)
            
            logger.info(f"Успешно получено {len(user_settings_list)} записей настроек")
            return user_settings_list
        except Exception as e:
            logger.error(f"Ошибка при получении всех пользовательских настроек: {str(e)}")
            raise DatabaseError(f"Ошибка при получении всех пользовательских настроек: {str(e)}")

    def update(self, user_settings: UserSettings) -> UserSettings:
        """
        Обновление пользовательских настроек.
        
        Args:
            user_settings: Объект пользовательских настроек для обновления
            
        Returns:
            UserSettings: Обновленный объект пользовательских настроек
            
        Raises:
            EntityUpdateError: Если произошла ошибка при обновлении настроек
        """
        try:
            if user_settings.id is None:
                raise EntityUpdateError("UserSettings", 0, "UserSettings ID is required for update")
                
            logger.info(f"Обновление настроек с ID: {user_settings.id}")
            
            query = """
                UPDATE user_settings 
                SET user_id = %s, setting_key = %s, setting_value = %s, updated_at = %s
                WHERE id = %s
            """
            params = (
                user_settings.user_id,
                user_settings.setting_key,
                user_settings.setting_value,
                user_settings.updated_at or datetime.now(),
                user_settings.id
            )
            
            self.db.execute_update(query, params)
            logger.info(f"Настройки с ID {user_settings.id} успешно обновлены")
            return user_settings
        except Exception as e:
            settings_id = user_settings.id or 0
            logger.error(f"Ошибка при обновлении настроек с ID {settings_id}: {str(e)}")
            raise EntityUpdateError("UserSettings", settings_id, str(e))

    def delete(self, user_settings: UserSettings) -> None:
        """
        Удаление пользовательских настроек.
        
        Args:
            user_settings: Объект пользовательских настроек для удаления
            
        Raises:
            EntityDeletionError: Если произошла ошибка при удалении настроек
        """
        try:
            if user_settings.id is None:
                raise EntityDeletionError("UserSettings", 0, "UserSettings ID is required for deletion")
                
            logger.info(f"Удаление настроек с ID: {user_settings.id}")
            
            query = "DELETE FROM user_settings WHERE id = %s"
            params = (user_settings.id,)
            
            self.db.execute_update(query, params)
            logger.info(f"Настройки с ID {user_settings.id} успешно удалены")
        except Exception as e:
            settings_id = user_settings.id or 0
            logger.error(f"Ошибка при удалении настроек с ID {settings_id}: {str(e)}")
            raise EntityDeletionError("UserSettings", settings_id, str(e))

    def delete_by_id(self, settings_id: int) -> None:
        """
        Удаление пользовательских настроек по ID.
        
        Args:
            settings_id: Идентификатор настроек для удаления
            
        Raises:
            EntityDeletionError: Если произошла ошибка при удалении настроек
        """
        try:
            logger.info(f"Удаление настроек по ID: {settings_id}")
            
            query = "DELETE FROM user_settings WHERE id = %s"
            params = (settings_id,)
            
            self.db.execute_update(query, params)
            logger.info(f"Настройки с ID {settings_id} успешно удалены")
        except Exception as e:
            logger.error(f"Ошибка при удалении настроек с ID {settings_id}: {str(e)}")
            raise EntityDeletionError("UserSettings", settings_id, str(e))