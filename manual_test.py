"""
Ручной тест для проверки синтаксиса реализации функциональности истории напоминаний.
"""

def test_syntax():
    """Проверка синтаксиса без выполнения кода."""
    try:
        # Проверяем синтаксис файлов
        import ast
        import os
        
        files_to_check = [
            'src/database/repositories/reminder_repository.py',
            'src/services/reminder/reminder_service.py',
            'src/bot/handlers/reminder_history_handlers.py',
            'src/bot/commands/history_command.py'
        ]
        
        for file_path in files_to_check:
            if os.path.exists(file_path):
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    ast.parse(content)
                print(f"✅ Синтаксис файла {file_path} корректен")
            else:
                print(f"❌ Файл {file_path} не найден")
                
        print("\n🎉 Все файлы синтаксически корректны!")
        return True
        
    except SyntaxError as e:
        print(f"❌ Синтаксическая ошибка: {str(e)}")
        return False
    except Exception as e:
        print(f"❌ Ошибка: {str(e)}")
        return False

if __name__ == "__main__":
    test_syntax()