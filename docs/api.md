# API Documentation

## Overview

This document describes the internal API structure of the Telegram Bot Assistant application.

## Database Models

### User
Represents a Telegram user in the system.

**Attributes:**
- `id` (int): Primary key
- `telegram_id` (int): Unique Telegram user ID
- `username` (str, optional): Telegram username
- `first_name` (str, optional): User's first name
- `last_name` (str, optional): User's last name
- `created_at` (datetime): Timestamp when user was created
- `last_active` (datetime, optional): Timestamp of last activity
- `settings` (dict): User-specific settings

### Reminder
Represents a user reminder.

**Attributes:**
- `id` (int): Primary key
- `user_id` (int): Foreign key to User
- `title` (str): Reminder title
- `description` (str, optional): Detailed description
- `remind_at` (datetime, optional): Time when reminder should trigger
- `recurrence_pattern` (str, optional): Pattern for recurring reminders
- `active` (bool): Whether reminder is active
- `created_at` (datetime): Timestamp when reminder was created
- `updated_at` (datetime, optional): Timestamp of last update

### Link
Represents a saved URL with metadata.

**Attributes:**
- `id` (int): Primary key
- `user_id` (int): Foreign key to User
- `url` (str): The saved URL
- `title` (str, optional): Page title
- `description` (str, optional): Page description
- `tags` (dict): User-defined tags
- `metadata` (dict): Extracted metadata
- `created_at` (datetime): Timestamp when link was saved
- `updated_at` (datetime, optional): Timestamp of last update

### Summary
Represents a content summary.

**Attributes:**
- `id` (int): Primary key
- `user_id` (int): Foreign key to User
- `link_id` (int, optional): Foreign key to Link
- `content` (str): Original content
- `summary_text` (str): Generated summary
- `content_type` (str): Type of content (default: "text")
- `summary_metadata` (dict): Metadata about the summary
- `created_at` (datetime): Timestamp when summary was created

### UserSettings
Represents user-specific configuration.

**Attributes:**
- `id` (int): Primary key
- `user_id` (int): Foreign key to User
- `setting_key` (str): Configuration key
- `setting_value` (str): Configuration value
- `updated_at` (datetime): Timestamp of last update

## Database Repositories

### UserRepository
Handles database operations for User entities.

**Methods:**
- `create(user: User) -> User`: Create a new user
- `get_by_id(user_id: int) -> User`: Get user by ID
- `get_by_telegram_id(telegram_id: int) -> User`: Get user by Telegram ID
- `get_all() -> List[User]`: Get all users
- `update(user: User) -> User`: Update a user
- `delete(user: User) -> None`: Delete a user
- `delete_by_id(user_id: int) -> None`: Delete user by ID

### ReminderRepository
Handles database operations for Reminder entities.

**Methods:**
- `create(reminder: Reminder) -> Reminder`: Create a new reminder
- `get_by_id(reminder_id: int) -> Reminder`: Get reminder by ID
- `get_all() -> List[Reminder]`: Get all reminders
- `get_due_reminders(current_time: datetime) -> List[Reminder]`: Get reminders due by current time
- `update(reminder: Reminder) -> Reminder`: Update a reminder
- `delete(reminder: Reminder) -> None`: Delete a reminder
- `delete_by_id(reminder_id: int) -> None`: Delete reminder by ID

### LinkRepository
Handles database operations for Link entities.

**Methods:**
- `create(link: Link) -> Link`: Create a new link
- `get_by_id(link_id: int) -> Link`: Get link by ID
- `get_all() -> List[Link]`: Get all links
- `update(link: Link) -> Link`: Update a link
- `delete(link: Link) -> None`: Delete a link
- `delete_by_id(link_id: int) -> None`: Delete link by ID

### SummaryRepository
Handles database operations for Summary entities.

**Methods:**
- `create(summary: Summary) -> Summary`: Create a new summary
- `get_by_id(summary_id: int) -> Summary`: Get summary by ID
- `get_all() -> List[Summary]`: Get all summaries
- `update(summary: Summary) -> Summary`: Update a summary
- `delete(summary: Summary) -> None`: Delete a summary
- `delete_by_id(summary_id: int) -> None`: Delete summary by ID

### UserSettingsRepository
Handles database operations for UserSettings entities.

**Methods:**
- `create(user_settings: UserSettings) -> UserSettings`: Create new user settings
- `get_by_id(settings_id: int) -> UserSettings`: Get settings by ID
- `get_by_user_and_key(user_id: int, setting_key: str) -> UserSettings`: Get settings by user and key
- `get_all() -> List[UserSettings]`: Get all user settings
- `update(user_settings: UserSettings) -> UserSettings`: Update user settings
- `delete(user_settings: UserSettings) -> None`: Delete user settings
- `delete_by_id(settings_id: int) -> None`: Delete user settings by ID

## Services

### OllamaService
Interface for interacting with the Ollama API.

**Methods:**
- `generate_text(prompt: str, model: str, options: dict) -> str`: Generate text using LLM
- `summarize_text(text: str, model: str, options: dict) -> str`: Summarize text using LLM

### WebExtractorService
Service for extracting content from web pages.

**Methods:**
- `extract_content(url: str) -> dict`: Extract content from a web page
- `clean_and_format_text(text: str) -> str`: Clean and format text content

### ReminderService
Business logic for managing reminders.

**Methods:**
- `create_reminder(user_id: int, title: str, description: str, remind_at: datetime) -> Reminder`: Create a new reminder
- `get_reminder_by_id(reminder_id: int) -> Reminder`: Get reminder by ID
- `get_all_reminders() -> List[Reminder]`: Get all reminders
- `update_reminder(reminder: Reminder) -> Reminder`: Update a reminder
- `delete_reminder(reminder: Reminder) -> None`: Delete a reminder
- `delete_reminder_by_id(reminder_id: int) -> None`: Delete reminder by ID
- `get_due_reminders(current_time: datetime) -> List[Reminder]`: Get due reminders
- `send_reminder_notification(reminder: Reminder) -> None`: Send reminder notification

## Bot Commands

### Start Command
Handles the `/start` command.

**Function:**
- `handle_start_command(message) -> str`: Process start command and return response

### Help Command
Handles the `/help` command.

**Function:**
- `handle_help_command(message) -> str`: Process help command and return response

### Remind Command
Handles the `/remind` command.

**Function:**
- `handle_remind_command(message) -> str`: Process remind command and return response

### Link Command
Handles the `/link` command.

**Function:**
- `handle_link_command(message) -> str`: Process link command and return response

### Summary Command
Handles the `/summary` command.

**Function:**
- `handle_summary_command(message) -> str`: Process summary command and return response

## Bot Handlers

### Reminder Handlers
Handles reminder-related messages.

**Functions:**
- `handle_reminder_creation(message) -> str`: Handle reminder creation
- `handle_reminder_deletion(message) -> str`: Handle reminder deletion
- `handle_reminder_list(message) -> str`: Handle reminder listing

### Link Handlers
Handles link-related messages.

**Functions:**
- `handle_link_save(message) -> str`: Handle link saving
- `handle_link_list(message) -> str`: Handle link listing
- `handle_link_search(message) -> str`: Handle link searching

### Summary Handlers
Handles summary-related messages.

**Functions:**
- `handle_summary_request(message) -> str`: Handle summary request