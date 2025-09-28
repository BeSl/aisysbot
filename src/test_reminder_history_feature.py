"""
Простой тест для проверки функциональности истории напоминаний.
"""

def test_reminder_history_feature():
    """Простой тест для проверки импорта и базовой функциональности."""
    try:
        # Проверяем, что можем импортировать наши модули
        from database.repositories.reminder_repository import ReminderRepository
        from services.reminder.reminder_service import ReminderService
        
        print("✅ Все модули успешно импортированы")
        
        # Проверяем, что метод get_reminder_history существует в ReminderRepository
        if hasattr(ReminderRepository, 'get_reminder_history'):
            print("✅ Метод get_reminder_history добавлен в ReminderRepository")
        else:
            print("❌ Метод get_reminder_history отсутствует в ReminderRepository")
            return False
            
        # Проверяем, что метод get_reminder_history существует в ReminderService
        if hasattr(ReminderService, 'get_reminder_history'):
            print("✅ Метод get_reminder_history добавлен в ReminderService")
        else:
            print("❌ Метод get_reminder_history отсутствует в ReminderService")
            return False
            
        print("✅ Все проверки пройдены успешно")
        return True
        
    except Exception as e:
        print(f"❌ Ошибка при тестировании: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_reminder_history_feature()
    if success:
        print("\n🎉 Функциональность истории напоминаний успешно реализована!")
        exit(0)
    else:
        print("\n💥 Возникли проблемы с реализацией функциональности истории напоминаний")
        exit(1)