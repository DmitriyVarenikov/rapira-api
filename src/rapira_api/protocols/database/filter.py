from typing import Generic, Protocol, TypeVar

T = TypeVar('T')  # Тип объекта (Isotropic, Fastener, Force)

class ObjectFilter(Generic[T], Protocol):

    def filter(self, objs: tuple[T, ...]) -> tuple[T, ...]:
        """
        Фильтрация объектов на основе заданного критерия.

        :param objs: Кортеж объектов для фильтрации
        :return: Отфильтрованный кортеж объектов

        Это метод должен быть реализован в подклассах для предоставления конкретной логики фильтрации.

        Подробнее: см. документацию ...
        """
        ...