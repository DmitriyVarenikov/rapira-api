from typing import Protocol, Optional, runtime_checkable, TYPE_CHECKING

if TYPE_CHECKING:
    from rapira_api.types import MeasurementSystemEnum



@runtime_checkable
class Fastener(Protocol):
    """Протокол объекта крепежа"""
    
    @property
    def name(self) -> str:
        """Имя крепежа"""
        ...
    
    @property
    def type_name(self) -> str:
        """Тип крепежа"""
        ...
    
    @property
    def standard_designation(self) -> str:
        """Обозначение стандарта (например, ГОСТ 7798-70)"""
        ...
    
    @property
    def standard_name(self) -> str:
        """Название стандарта (например, Винты с потайной головкой с углом 90° с прямым шлицем)"""
        ...
    
    @property
    def standard_loads(self) -> str:
        """Обозначение стандарта нагрузок (например, ОСТ 1 31100-80)"""
        ...
    
    @property
    def material_name(self) -> str:
        """Название материала (например, Сталь 10, 30ХГСА)"""
        ...
    
    @property
    def elastic_modulus(self) -> float:
        """Модуль упругости"""
        ...
    
    @property
    def diameter(self) -> float:
        """Диаметр крепежа"""
        ...
    
    @property
    def length(self) -> str:
        """Длина крепежа"""
        ...
    
    @property
    def ultimate_load(self) -> Optional[float]:
        """Разрушающая нагрузка на отрыв"""
        ...
    
    @property
    def shear_loads(self) -> Optional[float]:
        """Разрушающая нагрузка на срез"""
        ...
    
    @property
    def dimension(self) -> "MeasurementSystemEnum":
        """Возвращает текущую систему измерения"""
        ...