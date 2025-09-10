from typing import Protocol, TYPE_CHECKING

if TYPE_CHECKING:
    from .repositories import RepositoryMaterial, RepositoryFasteners, RepositoryForces
    from .notifier import RepositoryNotifier

class RepositoryManager(Protocol):
    """Протокол менеджера репозиториев доменных объектов"""

    @property
    def materials(self) -> 'RepositoryMaterial':
        """Репозиторий изотропных материалов"""
        ...

    @property
    def fasteners(self) -> 'RepositoryFasteners':
        """Репозиторий крепежных элементов"""
        ...

    @property
    def forces(self) -> 'RepositoryForces':
        """Репозиторий нагрузок"""
        ...

    @property
    def notifier(self) -> 'RepositoryNotifier':
        """Уведомитель о изменениях репозиториев"""
        ...
