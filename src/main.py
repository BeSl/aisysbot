"""
Основная точка входа в приложение Telegram бота-ассистента.
Инициализирует и запускает бота.
"""

import logging
import sys
import os

# Добавляем src в путь для импортов
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.bot.bot import Bot
from src.config.config_loader import ConfigLoader

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('logs/bot.log', mode='a', encoding='utf-8')
    ]
)

logger = logging.getLogger(__name__)


def main():
    """Основная функция для запуска бота."""
    try:
        logger.info("Запуск Telegram бота-ассистента")
        
        # Инициализация конфигурации
        config_loader = ConfigLoader()
        
        # Инициализация и запуск бота
        bot = Bot(config_loader)
        bot.run()
        
    except Exception as e:
        logger.error(f"Критическая ошибка при запуске бота: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()