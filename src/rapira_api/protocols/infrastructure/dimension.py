from typing import Protocol, runtime_checkable, TYPE_CHECKING

if TYPE_CHECKING:
    from rapira_api.types import MeasurementSystemEnum

@runtime_checkable
class SystemDimension(Protocol):
    """Протокол для подписки на изменение системы измерений в платформе.
    
    Определяет интерфейс для объектов, которые должны реагировать на изменение
    системы единиц измерения в платформе.
    Реализующие классы будут получать уведомления при смене системы измерений
    через метод set_dimension.
    """

    def set_dimension(self, dimension: "MeasurementSystemEnum") -> None:
        """Установка системы измерения"""
        ...

