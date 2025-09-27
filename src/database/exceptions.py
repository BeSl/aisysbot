class DatabaseError(Exception):
    """Базовый класс для всех исключений, связанных с базой данных."""
    pass


class EntityNotFoundError(DatabaseError):
    """Исключение, возникающее, когда сущность не найдена в базе данных."""
    def __init__(self, entity_type: str, entity_id: int):
        self.entity_type = entity_type
        self.entity_id = entity_id
        super().__init__(f"{entity_type} с ID {entity_id} не найден")


class EntityCreationError(DatabaseError):
    """Исключение, возникающее при ошибке создания сущности."""
    def __init__(self, entity_type: str, reason: str):
        self.entity_type = entity_type
        self.reason = reason
        super().__init__(f"Ошибка создания {entity_type}: {reason}")


class EntityUpdateError(DatabaseError):
    """Исключение, возникающее при ошибке обновления сущности."""
    def __init__(self, entity_type: str, entity_id: int, reason: str):
        self.entity_type = entity_type
        self.entity_id = entity_id
        self.reason = reason
        super().__init__(f"Ошибка обновления {entity_type} с ID {entity_id}: {reason}")


class EntityDeletionError(DatabaseError):
    """Исключение, возникающее при ошибке удаления сущности."""
    def __init__(self, entity_type: str, entity_id: int, reason: str):
        self.entity_type = entity_type
        self.entity_id = entity_id
        self.reason = reason
        message = f"Ошибка удаления {entity_type} с ID {entity_id}: {reason}"
        logger.error(f"EntityDeletionError: {message}")
        super().__init__(message)