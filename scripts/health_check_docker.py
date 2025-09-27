#!/usr/bin/env python3
"""
Script to check the health of services running in Docker for the Telegram Bot Assistant.
"""

import sys
import os
import time


def check_bot_health():
    """Check if the bot is responding."""
    try:
        # Check if we can access the bot container
        result = os.system("docker exec telegram-bot-assistant ls > /dev/null 2>&1")
        if result == 0:
            print("✓ Bot container is running")
            return True
        else:
            print("✗ Bot container is not running")
            return False
    except Exception as e:
        print(f"✗ Bot health check failed: {str(e)}")
        return False


def check_database_health():
    """Check if the database is healthy."""
    try:
        # Check if we can access the database container
        result = os.system("docker exec bot-postgres pg_isready > /dev/null 2>&1")
        if result == 0:
            print("✓ Database container is running and ready")
            return True
        else:
            print("✗ Database container is not ready")
            return False
    except Exception as e:
        print(f"✗ Database health check failed: {str(e)}")
        return False


def check_ollama_health():
    """Check if the Ollama service is healthy."""
    try:
        # Check if we can access the Ollama container
        result = os.system("docker exec bot-ollama ollama --version > /dev/null 2>&1")
        if result == 0:
            print("✓ Ollama container is running")
            return True
        else:
            print("✗ Ollama container is not running")
            return False
    except Exception as e:
        print(f"✗ Ollama health check failed: {str(e)}")
        return False


def check_service_connectivity():
    """Check connectivity between services."""
    try:
        # Check if bot can reach database
        result = os.system("docker exec telegram-bot-assistant nc -z postgres 5432 > /dev/null 2>&1")
        if result == 0:
            print("✓ Bot can reach database")
        else:
            print("✗ Bot cannot reach database")
            
        # Check if bot can reach Ollama
        result = os.system("docker exec telegram-bot-assistant nc -z ollama 11434 > /dev/null 2>&1")
        if result == 0:
            print("✓ Bot can reach Ollama service")
        else:
            print("✗ Bot cannot reach Ollama service")
            
        return True
    except Exception as e:
        print(f"✗ Service connectivity check failed: {str(e)}")
        return False


def health_check():
    """Run all health checks."""
    print("Running health checks for Telegram Bot Assistant services...")
    print()
    
    checks = [
        check_bot_health,
        check_database_health,
        check_ollama_health,
        check_service_connectivity
    ]
    
    results = []
    for check in checks:
        results.append(check())
        # Small delay between checks
        time.sleep(1)
    
    print()
    if all(results):
        print("✓ All services are healthy and running")
        return True
    else:
        print("✗ Some services are not healthy")
        return False


if __name__ == "__main__":
    success = health_check()
    sys.exit(0 if success else 1)