#!/usr/bin/env python3
"""
Debug script to test bot message handling.
"""

import asyncio
import sys
import os

# Add the src directory to the path
sys.path.insert(0, '/app/src')

from bot.commands.help_command import handle_help_command


class MockUser:
    def __init__(self, id=12345, username="testuser"):
        self.id = id
        self.username = username


class MockChat:
    def __init__(self, id=12345):
        self.id = id


class MockMessage:
    def __init__(self, user_id=12345, username="testuser", text="/help"):
        self.from_user = MockUser(user_id, username)
        self.chat = MockChat(user_id)
        self.text = text


class MockUpdate:
    def __init__(self, user_id=12345, username="testuser", text="/help"):
        self.message = MockMessage(user_id, username, text)


async def test_help_command_directly():
    """Test the help command function directly."""
    print("Testing help command function directly...")
    
    # Create a mock message
    mock_message = MockMessage()
    
    try:
        # Call the help command function directly
        result = await handle_help_command(mock_message)
        
        if result and isinstance(result, str):
            print("✓ Help command function executed successfully")
            print(f"✓ Result length: {len(result)} characters")
            print("✓ First 100 characters of result:")
            print(result[:100])
            return True
        else:
            print("✗ Help command function did not return a valid string")
            return False
            
    except Exception as e:
        print(f"✗ Error testing help command: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


async def main():
    """Main test function."""
    print("Starting bot debug test...")
    
    # Test the help command directly
    success = await test_help_command_directly()
    
    if success:
        print("\n✓ All tests passed! The command functions are working correctly.")
        print("If the bot is not responding in Telegram, the issue is likely in the message handling layer.")
    else:
        print("\n✗ Some tests failed!")
    
    return success


if __name__ == "__main__":
    # Run the test
    success = asyncio.run(main())
    sys.exit(0 if success else 1)