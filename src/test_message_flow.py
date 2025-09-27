#!/usr/bin/env python3
"""
Test script to verify the complete message flow in the bot.
"""

import asyncio
import sys
import os

# Add the src directory to the path
sys.path.insert(0, '/app/src')

# Use absolute imports since we're running from within the container
from config.config_loader import ConfigLoader
from bot.bot import Bot


class MockUser:
    def __init__(self, id=12345, username="testuser", first_name="Test", last_name="User"):
        self.id = id
        self.username = username
        self.first_name = first_name
        self.last_name = last_name


class MockChat:
    def __init__(self, id=12345):
        self.id = id


class MockMessage:
    def __init__(self, user_id=12345, username="testuser", text="/help"):
        self.from_user = MockUser(user_id, username)
        self.chat = MockChat(user_id)
        self.text = text
        self.message_id = 1
    
    async def reply_text(self, text):
        print(f"Replying to message {self.message_id} with text: {text}")


class MockUpdate:
    def __init__(self, user_id=12345, username="testuser", text="/help"):
        self.message = MockMessage(user_id, username, text)
        self.effective_user = MockUser(user_id, username)


class MockContext:
    def __init__(self):
        pass


async def test_message_flow():
    """Test the complete message flow."""
    print("Testing complete message flow...")
    
    # Create a bot instance
    bot = Bot()
    
    # Initialize the application
    bot.initialize_application()
    
    # Create mock update and context
    mock_update = MockUpdate()
    mock_context = MockContext()
    
    try:
        print("Testing /help command handler...")
        # Test the help command handler directly
        await bot._handle_help(mock_update, mock_context)
        print("✓ /help command handler executed without errors")
        
        print("Testing /start command handler...")
        # Test the start command handler
        await bot._handle_start(mock_update, mock_context)
        print("✓ /start command handler executed without errors")
        
        print("Testing text message handler...")
        # Test the text message handler
        await bot._handle_text_message(mock_update, mock_context)
        print("✓ Text message handler executed without errors")
        
        return True
        
    except Exception as e:
        print(f"✗ Error testing message flow: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    # Run the test
    success = asyncio.run(test_message_flow())
    sys.exit(0 if success else 1)