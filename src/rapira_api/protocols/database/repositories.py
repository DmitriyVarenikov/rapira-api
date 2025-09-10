from ._interfaces import _Repository
from ..domain import Isotropic, Fastener, Force


class RepositoryMaterial(_Repository[Isotropic]):
    """Репозиторий материалов"""
    ...

class RepositoryFasteners(_Repository[Fastener]):
    """Репозиторий крепежных элементов"""
    ...

class RepositoryForces(_Repository[Force]):
    """Репозиторий нагрузок"""
    ...



