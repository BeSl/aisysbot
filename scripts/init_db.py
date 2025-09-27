#!/usr/bin/env python3
"""
Script to initialize the database for the Telegram Bot Assistant.
"""

import sys
import os
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.config.config_loader import ConfigLoader


def init_database():
    """Initialize the database with required tables."""
    try:
        # Load configuration
        config_loader = ConfigLoader()
        
        # Get database configuration
        db_host = config_loader.get_setting('database.host', 'localhost')
        db_port = config_loader.get_setting('database.port', 5432)
        db_name = config_loader.get_setting('database.name', 'bot_assistant')
        db_user = config_loader.get_setting('database.user', 'bot_user')
        db_password = config_loader.get_setting('database.password', 'bot_password')
        
        print(f"Initializing database '{db_name}' on {db_host}:{db_port}")
        
        # Connect to PostgreSQL server (not specific database)
        conn = psycopg2.connect(
            host=db_host,
            port=db_port,
            user=db_user,
            password=db_password
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()
        
        # Create database if it doesn't exist
        cursor.execute("SELECT 1 FROM pg_catalog.pg_database WHERE datname = %s", (db_name,))
        exists = cursor.fetchone()
        if not exists:
            print(f"Creating database '{db_name}'")
            cursor.execute(f'CREATE DATABASE "{db_name}"')
        else:
            print(f"Database '{db_name}' already exists")
        
        # Close connection to default database
        cursor.close()
        conn.close()
        
        # Connect to the specific database
        conn = psycopg2.connect(
            host=db_host,
            port=db_port,
            database=db_name,
            user=db_user,
            password=db_password
        )
        cursor = conn.cursor()
        
        # Read and execute the initialization script
        init_script_path = os.path.join(os.path.dirname(__file__), '..', 'docker', 'postgres', 'init.sql')
        if os.path.exists(init_script_path):
            print("Executing database initialization script")
            with open(init_script_path, 'r', encoding='utf-8') as f:
                init_script = f.read()
                cursor.execute(init_script)
            conn.commit()
            print("Database initialization completed successfully")
        else:
            print(f"Initialization script not found at {init_script_path}")
        
        # Close connection
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"Error initializing database: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    init_database()