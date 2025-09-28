"""
Основной файл бота.
Содержит логику инициализации и запуска Telegram бота.
"""

import logging
import asyncio
import re
from telegram import Bot as TelegramBot
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from src.config.config_loader import ConfigLoader
from src.bot.commands.start_command import handle_start_command
from src.bot.commands.help_command import handle_help_command
from src.bot.commands.link_command import handle_link_command
from src.bot.commands.summary_command import handle_summary_command

# Настройка логирования
logger = logging.getLogger(__name__)


class Bot:
    """Основной класс бота."""
    
    def __init__(self, config_loader=None):
        """Инициализация бота."""
        self.config_loader = config_loader or ConfigLoader()
        self.bot_token = self.config_loader.get_setting('telegram.bot_token', 'YOUR_BOT_TOKEN')
        self.application = None
        logger.info("Инициализация бота")
    
    def initialize_application(self):
        """Инициализация приложения Telegram бота."""
        try:
            logger.info("Инициализация приложения Telegram бота")
            self.application = Application.builder().token(self.bot_token).build()
            
            # Регистрация обработчиков сообщений
            # We'll handle commands in the text message handler since CommandHandler has issues with Cyrillic
            self.application.add_handler(MessageHandler(filters.ALL, self._handle_text_message))
            
            logger.info("Приложение Telegram бота успешно инициализировано")
        except Exception as e:
            logger.error(f"Ошибка при инициализации приложения Telegram бота: {str(e)}")
            raise
    
    async def _handle_start(self, update, context):
        """Обработчик команды /start."""
        try:
            logger.info(f"Получена команда /start от пользователя {update.effective_user.id if update.effective_user else 'unknown'}")
            if not update.message:
                logger.warning("Update не содержит сообщения")
                return
                
            response = await handle_start_command(update.message)
            await update.message.reply_text(response)
            logger.info("Команда /start успешно обработана")
        except Exception as e:
            logger.error(f"Ошибка при обработке команды /start: {str(e)}")
            if update.message:
                await update.message.reply_text("Произошла ошибка при обработке вашей команды.")
    
    async def _handle_help(self, update, context):
        """Обработчик команды /help."""
        try:
            logger.info(f"Получена команда /help от пользователя {update.effective_user.id if update.effective_user else 'unknown'}")
            if not update.message:
                logger.warning("Update не содержит сообщения")
                return
                
            response = await handle_help_command(update.message)
            await update.message.reply_text(response)
            logger.info("Команда /help успешно обработана")
        except Exception as e:
            logger.error(f"Ошибка при обработке команды /help: {str(e)}")
            if update.message:
                await update.message.reply_text("Произошла ошибка при обработке вашей команды.")
    
    async def _handle_remind(self, update, context):
        """Обработчик команды /remind."""
        try:
            logger.info(f"Получена команда /remind от пользователя {update.effective_user.id if update.effective_user else 'unknown'}")
            if not update.message:
                logger.warning("Update не содержит сообщения")
                return
                
            # Import here to avoid circular imports
            from src.bot.handlers.reminder_handlers import handle_reminder_creation
            response = await handle_reminder_creation(update.message)
            await update.message.reply_text(response)
            logger.info("Команда /remind успешно обработана")
        except Exception as e:
            logger.error(f"Ошибка при обработке команды /remind: {str(e)}")
            if update.message:
                await update.message.reply_text("Произошла ошибка при обработке вашей команды.")
    
    async def _handle_link(self, update, context):
        """Обработчик команды /link."""
        try:
            logger.info(f"Получена команда /link от пользователя {update.effective_user.id if update.effective_user else 'unknown'}")
            if not update.message:
                logger.warning("Update не содержит сообщения")
                return
                
            response = await handle_link_command(update.message)
            await update.message.reply_text(response)
            logger.info("Команда /link успешно обработана")
        except Exception as e:
            logger.error(f"Ошибка при обработке команды /link: {str(e)}")
            if update.message:
                await update.message.reply_text("Произошла ошибка при обработке вашей команды.")
    
    async def _handle_summary(self, update, context):
        """Обработчик команды /summary."""
        try:
            logger.info(f"Получена команда /summary от пользователя {update.effective_user.id if update.effective_user else 'unknown'}")
            if not update.message:
                logger.warning("Update не содержит сообщения")
                return
                
            response = await handle_summary_command(update.message)
            await update.message.reply_text(response)
            logger.info("Команда /summary успешно обработана")
        except Exception as e:
            logger.error(f"Ошибка при обработке команды /summary: {str(e)}")
            if update.message:
                await update.message.reply_text("Произошла ошибка при обработке вашей команды.")

    async def _handle_history(self, update, context):
        """Обработчик команды /history."""
        try:
            logger.info(f"Получена команда /history от пользователя {update.effective_user.id if update.effective_user else 'unknown'}")
            if not update.message:
                logger.warning("Update не содержит сообщения")
                return
                
            # Import here to avoid circular imports
            from src.bot.commands.history_command import handle_history_command
            response = await handle_history_command(update.message)
            await update.message.reply_text(response)
            logger.info("Команда /history успешно обработана")
        except Exception as e:
            logger.error(f"Ошибка при обработке команды /history: {str(e)}")
            if update.message:
                await update.message.reply_text("Произошла ошибка при обработке вашей команды.")
    
    async def _handle_text_message(self, update, context):
        """Обработчик текстовых сообщений."""
        try:
            logger.info(f"Получено текстовое сообщение от пользователя {update.effective_user.id if update.effective_user else 'unknown'}")
            if not update.message or not update.message.text:
                logger.warning("Update не содержит текстового сообщения")
                return
                
            text = update.message.text
            logger.info(f"Текст сообщения: {text}")
            
            # Проверка на команды
            if text.startswith('/'):
                # Обработка команд
                command_parts = text.split(' ', 1)
                command = command_parts[0].lower()
                args = command_parts[1] if len(command_parts) > 1 else ""
                
                logger.info(f"Обнаружена команда: {command}")
                
                # Обработка команд
                if command == '/start':
                    await self._handle_start(update, context)
                    return
                elif command == '/help':
                    await self._handle_help(update, context)
                    return
                elif command == '/remind':
                    # For remind command, we need to modify the message to include the args
                    # We'll create a new message object with the full text
                    await self._handle_remind(update, context)
                    return
                elif command == '/link':
                    await self._handle_link(update, context)
                    return
                elif command == '/summary':
                    await self._handle_summary(update, context)
                    return
                elif command == '/history':
                    await self._handle_history(update, context)
                    return
                else:
                    logger.info(f"Неизвестная команда: {command}")
                    await update.message.reply_text("Неизвестная команда. Используйте /help для получения списка доступных команд.")
                    return
            
            # Проверка на URL в сообщении
            url_pattern = re.compile(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+')
            if url_pattern.search(text):
                logger.info("Обнаружен URL в сообщении")
                # Import here to avoid circular imports
                from src.bot.handlers.link_handlers import handle_link_save
                response = await handle_link_save(update.message)
                if response:
                    await update.message.reply_text(response)
            # Проверка на запрос напоминания
            elif "напомни" in text.lower() or "напомнить" in text.lower():
                logger.info("Обнаружен запрос напоминания в сообщении")
                # Import here to avoid circular imports
                from src.bot.handlers.reminder_handlers import handle_reminder_creation
                response = await handle_reminder_creation(update.message)
                await update.message.reply_text(response)
            else:
                logger.info("Обычное текстовое сообщение, без специальных команд")
        except Exception as e:
            logger.error(f"Ошибка при обработке текстового сообщения: {str(e)}")
            import traceback
            logger.error(f"Traceback: {traceback.format_exc()}")
    
    def run(self):
        """Запуск бота."""
        try:
            logger.info("Запуск бота")
            
            # Инициализация приложения
            self.initialize_application()
            
            # Запуск бота
            logger.info("Бот запущен и готов принимать сообщения")
            if self.application:
                self.application.run_polling()
        except Exception as e:
            logger.error(f"Ошибка при запуске бота: {str(e)}")
            raise