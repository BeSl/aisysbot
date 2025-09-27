#!/usr/bin/env python3
"""
Script to start the Telegram Bot Assistant.
"""

import sys
import os

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.bot.bot import Bot
from src.config.config_loader import ConfigLoader
import logging


def setup_logging():
    """Set up logging configuration."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )


def start_bot():
    """Start the Telegram bot."""
    try:
        print("Starting Telegram Bot Assistant")
        
        # Set up logging
        setup_logging()
        
        # Load configuration
        config_loader = ConfigLoader()
        
        # Initialize and run bot
        bot = Bot(config_loader)
        bot.run()
        
    except KeyboardInterrupt:
        print("\nBot stopped by user")
    except Exception as e:
        print(f"Error starting bot: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    start_bot()