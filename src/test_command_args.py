#!/usr/bin/env python3
"""
Test script to verify command argument handling.
"""

import asyncio
import sys
import os

# Add src to path for imports (same as main.py)
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.config.config_loader import ConfigLoader
from src.bot.bot import Bot
from telegram import Update, Message, User, Chat


class MockUser:
    def __init__(self, id=12345, username="testuser"):
        self.id = id
        self.username = username


class MockChat:
    def __init__(self, id=12345):
        self.id = id


class MockMessage:
    def __init__(self, text="/remind посмотреть кино через 3 минуты"):
        self.text = text
        self.from_user = MockUser()
        self.chat = MockChat()
        self.message_id = 1
    
    async def reply_text(self, text):
        print(f"Would reply with: {text}")


class MockUpdate:
    def __init__(self, text="/remind посмотреть кино через 3 минуты"):
        self.message = MockMessage(text)
        self.effective_user = MockUser()


async def test_command_processing():
    """Test the command processing directly."""
    print("Testing command processing...")
    
    # Create a bot instance
    bot = Bot()
    
    # Initialize the application
    bot.initialize_application()
    
    # Get the command handlers
    handlers = list(bot.application.handlers.keys())
    group_handlers = bot.application.handlers[0]
    
    # Test with a properly constructed Update object
    print("Testing with properly constructed Update object:")
    
    # Create a real Update object with a message
    user = User(id=12345, is_bot=False, first_name="Test", username="testuser")
    chat = Chat(id=12345, type="private")
    message = Message(
        message_id=1,
        from_user=user,
        chat=chat,
        date=1234567890,
        text="/remind посмотреть кино через 3 минуты"
    )
    update = Update(update_id=1, message=message)
    
    # Find the remind handler
    remind_handler = None
    for handler in group_handlers:
        if hasattr(handler, 'commands') and 'remind' in handler.commands:
            remind_handler = handler
            break
    
    if remind_handler:
        print(f"\nFound remind handler: {type(remind_handler).__name__}")
        print(f"Commands: {remind_handler.commands}")
        
        check_result = remind_handler.check_update(update)
        print(f"Check result: {check_result}")
        
        if check_result:
            print("Handler would process this command")
        else:
            print("Handler would NOT process this command")
            
        # Let's also check what the message looks like
        print(f"Message text: {update.message.text}")
        print(f"Message type: {type(update.message)}")
        
        # Let's test all handlers
        print("\nTesting all handlers:")
        for i, handler in enumerate(group_handlers):
            if hasattr(handler, 'commands'):
                print(f"Handler {i} ({type(handler).__name__}): Commands {handler.commands}")
                result = handler.check_update(update)
                print(f"  Check result: {result}")


if __name__ == "__main__":
    asyncio.run(test_command_processing())