import logging
import sys

# Создание логгера для модуля
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Создание обработчика для вывода в консоль
handler = logging.StreamHandler(sys.stdout)
handler.setLevel(logging.DEBUG)

# Создание форматировщика
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)

# Добавление обработчика к логгеру, если он еще не добавлен
if not logger.handlers:
    logger.addHandler(handler)

# Предотвращение повторного добавления обработчиков при повторной загрузке модуля
logger.propagate = False