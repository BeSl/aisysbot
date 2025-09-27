"""
Обработчик команды /start.
"""

import logging
from typing import Any

from src.database.repositories.user_repository import UserRepository
from src.database.models.user import User
from src.database.exceptions import EntityCreationError, EntityNotFoundError

# Настройка логирования
logger = logging.getLogger(__name__)


async def handle_start_command(message: Any) -> str:
    """
    Асинхронная функция для обработки команды /start.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        str: Приветственное сообщение для отправки пользоватю
    """
    try:
        logger.info(f"Обработка команды /start от пользователя {message.from_user.id}")
        
        # Извлечение информации о пользователе из сообщения
        telegram_id = message.from_user.id
        username = getattr(message.from_user, 'username', None)
        first_name = getattr(message.from_user, 'first_name', None)
        last_name = getattr(message.from_user, 'last_name', None)
        
        # Регистрация пользователя через UserRepository
        user_repository = UserRepository()
        registration_message = ""  # Инициализация переменной
        
        # Проверка, существует ли пользователь
        user_exists = False
        try:
            existing_user = user_repository.get_by_telegram_id(telegram_id)
            user_exists = True
            logger.info(f"Пользователь {telegram_id} уже существует в системе")
            registration_message = "С возвращением! Рад снова видеть вас в боте."
        except EntityNotFoundError:
            # Пользователь не существует, нужно создать
            user_exists = False
        
        # Создание объекта пользователя если он не существует
        if not user_exists:
            user = User(telegram_id=telegram_id, username=username, first_name=first_name, last_name=last_name)
            try:
                # Попытка создать пользователя
                created_user = user_repository.create(user)
                logger.info(f"Новый пользователь зарегистрирован: {created_user.telegram_id}")
                registration_message = "Добро пожаловать! Вы успешно зарегистрированы в системе."
            except EntityCreationError as e:
                # Если возникла ошибка при создании
                logger.error(f"Ошибка при создании пользователя {telegram_id}: {str(e)}")
                registration_message = "Произошла ошибка при регистрации. Пожалуйста, попробуйте позже."
        
        # Формирование приветственного сообщения
        welcome_message = f"""{registration_message}

Я ваш персональный ассистент, который может помочь вам с:
- Созданием напоминаний
- Сохранением и анализом ссылок
- Суммаризацией текстов и статей

Для получения списка всех доступных команд используйте /help"""
        
        logger.info(f"Команда /start успешно обработана для пользователя {telegram_id}")
        return welcome_message
        
    except Exception as e:
        logger.error(f"Ошибка при обработке команды /start для пользователя {message.from_user.id}: {str(e)}")
        return "Произошла ошибка при обработке вашей команды. Пожалуйста, попробуйте позже."