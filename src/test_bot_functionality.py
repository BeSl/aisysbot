#!/usr/bin/env python3
import asyncio
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from telegram import Bot
from config.config_loader import ConfigLoader

async def test_bot():
    config_loader = ConfigLoader()
    bot_token = config_loader.get_setting('telegram.bot_token', 'YOUR_BOT_TOKEN')
    bot = Bot(token=bot_token)
    print("Sending /help command...")
    await bot.send_message(chat_id=526930654, text='/help')
    print("Sent /help command")

if __name__ == "__main__":
    asyncio.run(test_bot())