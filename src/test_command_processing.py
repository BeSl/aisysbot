#!/usr/bin/env python3
"""
Test script to verify command processing functionality.
"""

import asyncio
import sys
import os

# Add the src directory to the path
sys.path.insert(0, '/app/src')

# Use relative imports since we're running from within the container
from bot.bot import Bot


class MockFromUser:
    def __init__(self, id=12345, username="testuser"):
        self.id = id
        self.username = username


class MockMessage:
    def __init__(self, user_id=12345, username="testuser"):
        self.from_user = MockFromUser(user_id, username)


class MockUpdate:
    def __init__(self, user_id=12345, username="testuser"):
        self.message = MockMessage(user_id, username)


class MockContext:
    def __init__(self):
        pass


async def test_command_handlers():
    """Test the command handlers directly."""
    print("Testing command handlers...")
    
    # Create a bot instance
    bot = Bot()
    
    # Create mock update and context
    mock_update = MockUpdate()
    mock_context = MockContext()
    
    try:
        print("Testing /help command handler...")
        # Test the help command handler
        await bot._handle_help(mock_update, mock_context)
        print("✓ /help command handler executed without errors")
        
        print("Testing /start command handler...")
        # Test the start command handler
        await bot._handle_start(mock_update, mock_context)
        print("✓ /start command handler executed without errors")
        
        return True
        
    except Exception as e:
        print(f"✗ Error testing command handlers: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    # Run the test
    success = asyncio.run(test_command_handlers())
    sys.exit(0 if success else 1)