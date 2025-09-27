"""
Обработчики сообщений для функциональности каталога ссылок.
"""

import logging
from typing import Any

from src.services.web_extractor.web_extractor_service import WebExtractorService
from src.database.repositories.link_repository import LinkRepository
from src.models.link import Link as LinkModel
from src.services.exceptions import WebExtractorServiceError
from src.database.exceptions import (
    DatabaseError,
    EntityCreationError,
    EntityNotFoundError
)

# Настройка логирования
logger = logging.getLogger(__name__)

# Инициализация сервисов и репозиториев
web_extractor_service = WebExtractorService()
link_repository = LinkRepository()


async def handle_link_save(message: Any) -> str:
    """
    Обработчик сохранения ссылки.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        Строка с результатом операции
    """
    try:
        logger.info("Начало обработки сохранения ссылки")
        
        # Извлечение URL из сообщения
        # Предполагаем, что сообщение содержит текст со ссылкой
        url = message.text.strip() if hasattr(message, 'text') else ""
        
        if not url:
            logger.warning("Пустое сообщение или отсутствует текст")
            return "Пожалуйста, отправьте ссылку для сохранения."
        
        # Извлечение информации из ссылки
        logger.info(f"Извлечение информации из ссылки: {url}")
        extracted_data = web_extractor_service.extract_content(url)
        
        # Создание объекта ссылки
        user_id = message.from_user.id if hasattr(message, 'from_user') and hasattr(message.from_user, 'id') else 0
        link = LinkModel(
            user_id=user_id,
            url=extracted_data['url'],
            title=extracted_data.get('title', ''),
            description=extracted_data.get('description', '')
        )
        
        # Сохранение ссылки в базе данных
        logger.info(f"Сохранение ссылки в базе данных для пользователя {user_id}")
        # Поскольку LinkRepository в текущей реализации не имеет асинхронных методов,
        # мы будем использовать синхронные методы
        saved_link = link_repository.create(link)
        
        logger.info(f"Ссылка успешно сохранена с ID {saved_link.id if hasattr(saved_link, 'id') else 'unknown'}")
        return f"Ссылка '{saved_link.title}' успешно сохранена!"
        
    except WebExtractorServiceError as e:
        logger.error(f"Ошибка при извлечении информации из ссылки: {str(e)}")
        return f"Ошибка при извлечении информации из ссылки: {str(e)}"
    except EntityCreationError as e:
        logger.error(f"Ошибка при сохранении ссылки в базе данных: {str(e)}")
        return f"Ошибка при сохранении ссылки: {str(e)}"
    except Exception as e:
        logger.error(f"Неожиданная ошибка при сохранении ссылки: {str(e)}")
        return f"Произошла ошибка при сохранении ссылки: {str(e)}"


async def handle_link_list(message: Any) -> str:
    """
    Обработчик отображения списка ссылок.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        Строка с результатом операции (список ссылок)
    """
    try:
        logger.info("Начало обработки запроса списка ссылок")
        
        # Получение ID пользователя
        user_id = message.from_user.id if hasattr(message, 'from_user') and hasattr(message.from_user, 'id') else 0
        
        # Получение всех ссылок пользователя
        logger.info(f"Получение списка ссылок для пользователя {user_id}")
        # Поскольку LinkRepository в текущей реализации не имеет асинхронных методов,
        # мы будем использовать синхронные методы
        all_links = link_repository.get_all()
        
        # Фильтрация ссылок по пользователю
        user_links = [link for link in all_links if link.user_id == user_id]
        
        if not user_links:
            logger.info(f"Для пользователя {user_id} не найдено ссылок")
            return "У вас пока нет сохраненных ссылок."
        
        # Формирование списка ссылок
        links_list = "\n".join([
            f"{i+1}. {link.title or link.url}" 
            for i, link in enumerate(user_links)
        ])
        
        logger.info(f"Успешно получено {len(user_links)} ссылок для пользователя {user_id}")
        return f"Ваши сохраненные ссылки:\n{links_list}"
        
    except DatabaseError as e:
        logger.error(f"Ошибка при получении списка ссылок: {str(e)}")
        return f"Ошибка при получении списка ссылок: {str(e)}"
    except Exception as e:
        logger.error(f"Неожиданная ошибка при получении списка ссылок: {str(e)}")
        return f"Произошла ошибка при получении списка ссылок: {str(e)}"


async def handle_link_search(message: Any) -> str:
    """
    Обработчик поиска ссылок.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        Строка с результатом операции (найденные ссылки)
    """
    try:
        logger.info("Начало обработки поиска ссылок")
        
        # Извлечение поискового запроса из сообщения
        search_query = message.text.strip() if hasattr(message, 'text') else ""
        
        if not search_query:
            logger.warning("Пустой поисковый запрос")
            return "Пожалуйста, укажите поисковый запрос."
        
        # Получение ID пользователя
        user_id = message.from_user.id if hasattr(message, 'from_user') and hasattr(message.from_user, 'id') else 0
        
        # Получение всех ссылок пользователя
        logger.info(f"Получение списка ссылок для пользователя {user_id} для поиска")
        # Поскольку LinkRepository в текущей реализации не имеет асинхронных методов,
        # мы будем использовать синхронные методы
        all_links = link_repository.get_all()
        
        # Фильтрация ссылок по пользователю
        user_links = [link for link in all_links if link.user_id == user_id]
        
        # Поиск по заголовкам и описаниям
        found_links = [
            link for link in user_links 
            if search_query.lower() in (link.title or '').lower() or 
               search_query.lower() in (link.description or '').lower()
        ]
        
        if not found_links:
            logger.info(f"По запросу '{search_query}' для пользователя {user_id} ничего не найдено")
            return f"По запросу '{search_query}' ничего не найдено."
        
        # Формирование списка найденных ссылок
        links_list = "\n".join([
            f"{i+1}. {link.title or link.url}" 
            for i, link in enumerate(found_links)
        ])
        
        logger.info(f"По запросу '{search_query}' найдено {len(found_links)} ссылок для пользователя {user_id}")
        return f"Найденные ссылки:\n{links_list}"
        
    except DatabaseError as e:
        logger.error(f"Ошибка при поиске ссылок: {str(e)}")
        return f"Ошибка при поиске ссылок: {str(e)}"
    except Exception as e:
        logger.error(f"Неожиданная ошибка при поиске ссылок: {str(e)}")
        return f"Произошла ошибка при поиске ссылок: {str(e)}"