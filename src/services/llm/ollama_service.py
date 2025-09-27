"""
Сервис для взаимодействия с Ollama API.
"""

import json
import logging
import requests
from typing import Optional, Dict, Any

from src.config.config_loader import ConfigLoader
from src.services.exceptions import LLMServiceError

# Настройка логирования
logger = logging.getLogger(__name__)


class OllamaService:
    """Класс для работы с Ollama API."""

    def __init__(self, config_loader: Optional[ConfigLoader] = None):
        """
        Инициализация сервиса Ollama.
        
        Args:
            config_loader: Загрузчик конфигурации (опционально)
        """
        self.config_loader = config_loader or ConfigLoader()
        self.base_url = self.config_loader.get_setting('llm.ollama_url', 'http://localhost:11434')
        self.default_model = self.config_loader.get_setting('llm.default_model', 'llama3')
        self.summarization_model = self.config_loader.get_setting('llm.summarization_model', 'llama3')
        self.timeout = self.config_loader.get_setting('llm.timeout', 120)
        
        logger.info(f"Инициализирован OllamaService с URL: {self.base_url}")

    def _make_request(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Выполнение POST-запроса к Ollama API.
        
        Args:
            endpoint: Конечная точка API
            data: Данные для отправки в теле запроса
            
        Returns:
            Ответ от API в формате JSON
            
        Raises:
            LLMServiceError: При ошибках взаимодействия с API
        """
        url = f"{self.base_url}{endpoint}"
        headers = {'Content-Type': 'application/json'}
        
        try:
            logger.debug(f"Отправка запроса к {url} с данными: {data}")
            response = requests.post(url, headers=headers, json=data, timeout=self.timeout)
            response.raise_for_status()
            result = response.json()
            logger.debug(f"Получен ответ от API: {result}")
            return result
        except requests.exceptions.RequestException as e:
            logger.error(f"Ошибка при выполнении запроса к Ollama API: {str(e)}")
            raise LLMServiceError(f"Ошибка при выполнении запроса к Ollama API: {str(e)}", e)
        except json.JSONDecodeError as e:
            logger.error(f"Ошибка при декодировании JSON ответа: {str(e)}")
            raise LLMServiceError(f"Ошибка при декодировании JSON ответа: {str(e)}", e)

    def generate_text(self, prompt: str, model: Optional[str] = None, options: Optional[Dict] = None) -> str:
        """
        Генерация текста с помощью LLM.
        
        Args:
            prompt: Текст запроса
            model: Модель для генерации (опционально, используется default_model по умолчанию)
            options: Дополнительные параметры для модели (опционально)
            
        Returns:
            Сгенерированный текст
            
        Raises:
            LLMServiceError: При ошибках генерации текста
        """
        try:
            model_name = model or self.default_model
            logger.info(f"Генерация текста с использованием модели {model_name}")
            
            data = {
                "model": model_name,
                "prompt": prompt,
                "stream": False
            }
            
            if options:
                data["options"] = options
                
            response = self._make_request("/api/generate", data)
            generated_text = response.get("response", "")
            
            logger.info(f"Текст успешно сгенерирован с помощью модели {model_name}")
            return generated_text
        except Exception as e:
            logger.error(f"Ошибка при генерации текста: {str(e)}")
            raise LLMServiceError(f"Ошибка при генерации текста: {str(e)}", e)

    def summarize_text(self, text: str, model: Optional[str] = None, options: Optional[Dict] = None) -> str:
        """
        Суммаризация текста с помощью LLM.
        
        Args:
            text: Текст для суммаризации
            model: Модель для суммаризации (опционально, используется summarization_model по умолчанию)
            options: Дополнительные параметры для модели (опционально)
            
        Returns:
            Суммаризованный текст
            
        Raises:
            LLMServiceError: При ошибках суммаризации текста
        """
        try:
            model_name = model or self.summarization_model
            logger.info(f"Суммаризация текста с использованием модели {model_name}")
            
            # Формируем промт для суммаризации
            prompt = f"Пожалуйста, предоставьте краткое содержание следующего текста:\n\n{text}"
            
            data = {
                "model": model_name,
                "prompt": prompt,
                "stream": False
            }
            
            if options:
                data["options"] = options
                
            response = self._make_request("/api/generate", data)
            summary = response.get("response", "")
            
            logger.info(f"Текст успешно суммаризирован с помощью модели {model_name}")
            return summary
        except Exception as e:
            logger.error(f"Ошибка при суммаризации текста: {str(e)}")
            raise LLMServiceError(f"Ошибка при суммаризации текста: {str(e)}", e)