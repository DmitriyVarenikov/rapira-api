from typing import TypeVar, Generic, Union, Optional, Protocol, TYPE_CHECKING, overload, Optional

if TYPE_CHECKING:
    from .filter import ObjectFilter

T = TypeVar('T')  # Тип объекта (Isotropic, Fastener, Force)



class _Repository(Generic[T], Protocol):
    """Базовый протокол репозитория"""
    
    @overload
    def get(self, name: str) -> Optional[T]: ...
    @overload
    def get(self, name: Union[list[str], tuple[str, ...]]) -> Optional[tuple[T, ...]]: ...
    def get(
        self, name: Union[str, list[str], tuple[str, ...]]
    ) -> Optional[Union[T, tuple[T, ...]]]:
        ...

    def get_all(self) -> tuple[T, ...]:
        """Получение всех объектов"""
        ...
    
    def get_names(self, object_filter: Optional['ObjectFilter[T]'] = None) -> tuple[str, ...]:
        """Получение имен объектов с фильтрацией"""
        ...
    
    def get_count(self) -> int:
        """Количество объектов"""
        ...
    
    def is_obj(self, obj_name: str) -> bool:
        """Проверка существования объекта"""
        ...