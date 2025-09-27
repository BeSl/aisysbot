#!/usr/bin/env python3
"""
Minimal test to check if CommandHandler works.
"""

import asyncio
from telegram import Update, Message, User, Chat
from telegram.ext import Application, CommandHandler


async def test_handler(update, context):
    print("Command received!")
    print(f"Args: {context.args}")


async def minimal_test():
    """Test CommandHandler with minimal setup."""
    print("Testing CommandHandler...")
    
    # Create application
    app = Application.builder().token("dummy_token").build()
    
    # Add handler
    app.add_handler(CommandHandler("test", test_handler))
    
    # Get handlers
    handlers = app.handlers[0]
    print(f"Number of handlers: {len(handlers)}")
    
    # Create a real Update object
    user = User(id=12345, is_bot=False, first_name="Test", username="testuser")
    chat = Chat(id=12345, type="private")
    message = Message(
        message_id=1,
        from_user=user,
        chat=chat,
        date=1234567890,
        text="/test hello world"
    )
    update = Update(update_id=1, message=message)
    
    # Test the handler
    for handler in handlers:
        print(f"Handler: {type(handler).__name__}")
        if hasattr(handler, 'commands'):
            print(f"Commands: {handler.commands}")
        result = handler.check_update(update)
        print(f"Check result: {result}")
        
        if result:
            print("Handler would process this update")
            # Create a context and test
            from telegram.ext import CallbackContext
            context = CallbackContext(app)
            handler.collect_additional_context(context, update, app, result)
            await handler.callback(update, context)
        else:
            print("Handler would NOT process this update")


if __name__ == "__main__":
    asyncio.run(minimal_test())