"""
Обработчики сообщений для функциональности суммаризации.
"""

import logging
from typing import Any

from src.services.llm.ollama_service import OllamaService
from src.services.exceptions import LLMServiceError

# Настройка логирования
logger = logging.getLogger(__name__)

# Инициализация сервиса
llm_service = OllamaService()


async def handle_summary_request(message: Any) -> str:
    """
    Обработчик запроса суммаризации.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        Строка с результатом операции (суммаризация текста)
    """
    try:
        logger.info("Начало обработки запроса суммаризации")
        
        # Извлечение текста для суммаризации из сообщения
        text = message.text.strip() if hasattr(message, 'text') else ""
        
        if not text:
            logger.warning("Пустое сообщение для суммаризации")
            return "Пожалуйста, отправьте текст для суммаризации."
        
        # Генерация суммаризации с помощью LLM
        logger.info("Генерация суммаризации с помощью LLM")
        summary = llm_service.summarize_text(text)
        
        if not summary:
            logger.warning("Суммаризация вернула пустой результат")
            return "Не удалось создать суммаризацию текста."
        
        logger.info("Суммаризация успешно сгенерирована")
        return f"Суммаризация:\n{summary}"
        
    except LLMServiceError as e:
        logger.error(f"Ошибка при использовании LLM сервиса для суммаризации: {str(e)}")
        return f"Ошибка при создании суммаризации: {str(e)}"
    except Exception as e:
        logger.error(f"Неожиданная ошибка при создании суммаризации: {str(e)}")
        return f"Произошла ошибка при создании суммаризации: {str(e)}"


async def handle_summary_list(message: Any) -> str:
    """
    Обработчик отображения списка суммаризаций.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        Строка с результатом операции (информация о суммаризациях)
    """
    try:
        logger.info("Начало обработки запроса списка суммаризаций")
        
        # В текущей реализации нет хранилища для суммаризаций,
        # поэтому возвращаем информацию о том, что функционал ограничен
        logger.info("Список суммаризаций недоступен - нет хранилища")
        return "Функционал просмотра истории суммаризаций пока не реализован."
        
    except Exception as e:
        logger.error(f"Неожиданная ошибка при получении списка суммаризаций: {str(e)}")
        return f"Произошла ошибка при получении списка суммаризаций: {str(e)}"


async def handle_summary_delete(message: Any) -> str:
    """
    Обработчик удаления суммаризации.
    
    Args:
        message: Объект сообщения от Telegram бота
        
    Returns:
        Строка с результатом операции
    """
    try:
        logger.info("Начало обработки удаления суммаризации")
        
        # В текущей реализации нет хранилища для суммаризаций,
        # поэтому возвращаем информацию о том, что функционал ограничен
        logger.info("Удаление суммаризаций недоступно - нет хранилища")
        return "Функционал удаления суммаризаций пока не реализован."
        
    except Exception as e:
        logger.error(f"Неожиданная ошибка при удалении суммаризации: {str(e)}")
        return f"Произошла ошибка при удалении суммаризации: {str(e)}"