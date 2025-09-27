"""
Загрузчик конфигурации приложения.
"""

import json
import os
from typing import Any, Optional


class ConfigLoader:
    """Класс для загрузки и управления конфигурацией приложения."""

    def __init__(self, config_file_path: str = "config/app_settings.json"):
        """Инициализация загрузчика конфигурации."""
        self.config_file_path = config_file_path
        self._config = {}
        self.load_config()

    def load_config(self) -> None:
        """Загрузка конфигурации из файла."""
        if os.path.exists(self.config_file_path):
            with open(self.config_file_path, 'r', encoding='utf-8') as f:
                self._config = json.load(f)
        # If config file doesn't exist, we'll rely on environment variables

    def get_setting(self, key: str, default: Optional[Any] = None) -> Any:
        """
        Получение значения настройки по ключу.
        
        Args:
            key: Ключ настройки (например, 'llm.ollama_url')
            default: Значение по умолчанию, если ключ не найден
            
        Returns:
            Значение настройки или значение по умолчанию
        """
        # First, check environment variables
        env_key = key.replace('.', '_').upper()
        env_value = os.environ.get(env_key)
        if env_value is not None:
            # Try to convert to appropriate type
            if isinstance(default, int):
                try:
                    return int(env_value)
                except ValueError:
                    pass
            elif isinstance(default, bool):
                return env_value.lower() in ('true', '1', 'yes', 'on')
            return env_value
        
        # Then check config file
        keys = key.split('.')
        value = self._config
        
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default

    def reload_config(self) -> None:
        """Перезагрузка конфигурации из файла."""
        self.load_config()