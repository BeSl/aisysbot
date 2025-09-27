#!/usr/bin/env python3
"""
Simple test script to verify bot functionality.
"""

import asyncio
import sys
import os

# Add the src directory to the path
sys.path.insert(0, '/app/src')

# Test just the command functions directly
from bot.commands.help_command import handle_help_command


class MockUser:
    def __init__(self, id=12345, username="testuser", first_name="Test", last_name="User"):
        self.id = id
        self.username = username
        self.first_name = first_name
        self.last_name = last_name


class MockMessage:
    def __init__(self, user_id=12345, username="testuser", text="/help"):
        self.from_user = MockUser(user_id, username)
        self.text = text


async def test_commands():
    """Test the command functions directly."""
    print("Testing command functions directly...")
    
    # Create mock message
    mock_message = MockMessage()
    
    try:
        print("Testing /help command...")
        result = await handle_help_command(mock_message)
        print(f"✓ /help command returned: {len(result) if result else 0} characters")
        if result:
            print("First 100 characters of help response:")
            print(result[:100])
        
        print("✓ Command functions work correctly!")
        return True
        
    except Exception as e:
        print(f"✗ Error testing commands: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    # Run the test
    success = asyncio.run(test_commands())
    sys.exit(0 if success else 1)