from typing import Protocol, Optional, runtime_checkable, TYPE_CHECKING

if TYPE_CHECKING:
    from rapira_api.types import MeasurementSystemEnum

@runtime_checkable
class Isotropic(Protocol):
    """Протокол объекта изотропного материала"""
    
    @property
    def name(self) -> str:
        """Имя материала"""
        ...
    
    @property
    def type_name(self) -> str:
        """Тип материала"""
        ...
    
    @property
    def brand(self) -> str:
        """Марка материала"""
        ...
    
    @property
    def type_of_processing(self) -> str:
        """Тип обработки материала"""
        ...
    
    @property
    def product_type(self) -> str:
        """Тип полуфабриката"""
        ...
    
    @property
    def nd(self) -> str:
        """Обозначение стандарта"""
        ...
    
    @property
    def fiber_direction(self) -> str:
        """Направление волокон относительно прокатки"""
        ...
    
    @property
    def ultimate_stress(self) -> float:
        """Предел прочности при растяжении"""
        ...
    
    @property
    def yield_stress(self) -> float:
        """Предел текучести при растяжении"""
        ...
    
    @property
    def compressive_yield_stress(self) -> float:
        """Предел текучести при сжатии"""
        ...
    
    @property
    def elastic_stress(self) -> float:
        """Предел пропорциональности при растяжении"""
        ...
    
    @property
    def compressive_elastic_stress(self) -> float:
        """Предел пропорциональности при сжатии"""
        ...
    
    @property
    def elastic_modulus(self) -> float:
        """Модуль упругости при растяжении"""
        ...
    
    @property
    def compressive_elastic_modulus(self) -> float:
        """Модуль упругости при сжатии"""
        ...
    
    @property
    def shear_modulus(self) -> float:
        """Модуль сдвига"""
        ...
    
    @property
    def d(self) -> Optional[float]:
        """Относительное удлинение при растяжении"""
        ...
    
    @property
    def poisson_ratio(self) -> float:
        """Коэффициент Пуассона"""
        ...
    
    @property
    def density(self) -> Optional[float]:
        """Плотность материала"""
        ...
    
    @property
    def dimension(self) -> "MeasurementSystemEnum":
        """Возвращает текущую систему измерения""" 
        ...