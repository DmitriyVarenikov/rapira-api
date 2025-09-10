from enum import Enum

class MeasurementSystemEnum(Enum):
    """Перечисление системы измерения"""
    N = 0
    KGS = 1

class UserObjectsEnum(Enum):
    """Перечисление типов пользовательских объектов"""
    ISOTROPIC = "isotropic"
    FORCE = "force"
    FASTENER = "fastener"

class KeysAction(Enum):
    """Перечисление действия для контекстного меню"""
    ADD = "Добавить"
    OPEN = "Открыть"
    DELETE = "Удалить"
    CREATE = "Создать"
    SAVE = "Сохранить"
    LOAD = "Загрузить"
    INFO = "Информация"