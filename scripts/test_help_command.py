#!/usr/bin/env python3
"""
Test script to verify the help command functionality.
"""

import sys
import os
import asyncio

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.bot.commands.help_command import handle_help_command


class MockUser:
    def __init__(self, id):
        self.id = id


class MockFromUser:
    def __init__(self, id):
        self.id = id


class MockMessage:
    def __init__(self, user_id=12345):
        self.from_user = MockFromUser(user_id)


async def test_help_command():
    """Test the help command function."""
    print("Testing help command...")
    
    # Create a mock message
    mock_message = MockMessage()
    
    try:
        # Call the help command function
        result = await handle_help_command(mock_message)
        
        # Check if we got a result
        if result and isinstance(result, str):
            print("✓ Help command function executed successfully")
            print("✓ Result is a string")
            print(f"✓ Result length: {len(result)} characters")
            
            # Check if the result contains expected content
            expected_keywords = ["Доступные команды", "/start", "/help", "/remind", "/link", "/summary"]
            found_keywords = [keyword for keyword in expected_keywords if keyword in result]
            
            if len(found_keywords) > 0:
                print(f"✓ Found {len(found_keywords)} expected keywords: {', '.join(found_keywords)}")
                print("✓ Help command is working correctly")
                return True
            else:
                print("✗ Did not find expected keywords in the result")
                print("Result preview:")
                print(result[:200] + "..." if len(result) > 200 else result)
                return False
        else:
            print("✗ Help command function did not return a valid string")
            return False
            
    except Exception as e:
        print(f"✗ Error testing help command: {str(e)}")
        return False


if __name__ == "__main__":
    # Run the test
    success = asyncio.run(test_help_command())
    sys.exit(0 if success else 1)