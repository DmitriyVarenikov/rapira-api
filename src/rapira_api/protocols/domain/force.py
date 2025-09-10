from typing import Protocol, runtime_checkable, Iterator, TYPE_CHECKING

if TYPE_CHECKING:
    from rapira_api.types import MeasurementSystemEnum

ForceVector = tuple[float, float, float, float, float, float]
# порядок: (Px, Py, Pz, Mx, My, Mz)

@runtime_checkable
class Force(Protocol):
    """Итерируемый набор сил/моментов"""

    @property
    def name(self) -> str:
        """Имя объекта"""
        ...
    
    @property
    def dimension(self) -> "MeasurementSystemEnum":
        """Возвращает текущую систему измерения"""
        ...

    @property
    def px(self) -> tuple[float, ...]:
        """Сила вдоль оси X"""
        ...
    @property
    def py(self) -> tuple[float, ...]:
        """Сила вдоль оси Y"""
        ...
    @property
    def pz(self) -> tuple[float, ...]:
        """Сила вдоль оси Z"""
        ...
    @property
    def mx(self) -> tuple[float, ...]:
        """Момент относительно оси X"""
        ...
    @property
    def my(self) -> tuple[float, ...]:
        """Момент относительно оси Y"""
        ...
    @property
    def mz(self) -> tuple[float, ...]:
        """Момент относительно оси Z"""
        ...

    def __iter__(self) -> Iterator[ForceVector]:
        """Итератор по векторам сил/моментов"""
        ...
    def __len__(self) -> int:
        """Длина набора сил/моментов"""
        ...
