#!/usr/bin/env python3
"""
Script to check the health of services for the Telegram Bot Assistant.
"""

import sys
import os
import requests
import psycopg2
from src.config.config_loader import ConfigLoader


def check_database_health():
    """Check if the database is healthy."""
    try:
        config_loader = ConfigLoader()
        
        db_host = config_loader.get_setting('database.host', 'localhost')
        db_port = config_loader.get_setting('database.port', 5432)
        db_name = config_loader.get_setting('database.name', 'bot_assistant')
        db_user = config_loader.get_setting('database.user', 'bot_user')
        db_password = config_loader.get_setting('database.password', 'bot_password')
        
        conn = psycopg2.connect(
            host=db_host,
            port=db_port,
            database=db_name,
            user=db_user,
            password=db_password
        )
        cursor = conn.cursor()
        cursor.execute('SELECT 1')
        cursor.fetchone()
        cursor.close()
        conn.close()
        
        print("✓ Database is healthy")
        return True
    except Exception as e:
        print(f"✗ Database health check failed: {str(e)}")
        return False


def check_ollama_health():
    """Check if the Ollama service is healthy."""
    try:
        config_loader = ConfigLoader()
        ollama_url = config_loader.get_setting('llm.ollama_url', 'http://localhost:11434')
        
        response = requests.get(f"{ollama_url}/api/tags", timeout=10)
        if response.status_code == 200:
            print("✓ Ollama service is healthy")
            return True
        else:
            print(f"✗ Ollama service health check failed: Status code {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Ollama service health check failed: {str(e)}")
        return False


def check_bot_health():
    """Check if the bot configuration is valid."""
    try:
        config_loader = ConfigLoader()
        bot_token = config_loader.get_setting('telegram.bot_token', 'YOUR_BOT_TOKEN')
        
        if bot_token and bot_token != 'YOUR_BOT_TOKEN':
            print("✓ Bot configuration is valid")
            return True
        else:
            print("✗ Bot configuration is invalid: Missing or default BOT_TOKEN")
            return False
    except Exception as e:
        print(f"✗ Bot configuration check failed: {str(e)}")
        return False


def health_check():
    """Run all health checks."""
    print("Running health checks for Telegram Bot Assistant services...")
    
    checks = [
        check_database_health,
        check_ollama_health,
        check_bot_health
    ]
    
    results = []
    for check in checks:
        results.append(check())
    
    if all(results):
        print("\n✓ All services are healthy")
        return True
    else:
        print("\n✗ Some services are not healthy")
        return False


if __name__ == "__main__":
    success = health_check()
    sys.exit(0 if success else 1)