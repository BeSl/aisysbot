#!/usr/bin/env python3
"""
Script to send a test message to the bot.
"""

import asyncio
import sys
import os
import time

# Add src to path for imports (same as main.py)
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from telegram import Bot
from config.config_loader import ConfigLoader


async def send_test_message():
    """Send a test message to the bot."""
    config_loader = ConfigLoader()
    bot_token = config_loader.get_setting('telegram.bot_token', 'YOUR_BOT_TOKEN')
    
    bot = Bot(token=bot_token)
    # Replace with your chat ID
    await bot.send_message(chat_id=526930654, text='/help')
    print("Sent /help command to bot")


if __name__ == "__main__":
    asyncio.run(send_test_message())