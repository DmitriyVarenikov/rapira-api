from typing import Protocol, Callable

class Signal(Protocol):
    def connect(self, slot: Callable[[], None]) -> None:
        """Подписка на событие. Слот вызывается без аргументов."""
        ...

class RepositoryNotifier(Protocol):
    """Протокол уведомлений об изменениях репозиториев доменных объектов.
    Сигналы не передают данные — только факт события.
    """

    @property
    def S_FASTENER(self) -> Signal:
        """Изменение репозитория крепежа (добавление/удаление)."""
        ...

    @property
    def S_ISOTROPIC(self) -> Signal:
        """Изменение репозитория изотропных материалов (добавление/удаление)."""
        ...

    @property
    def S_FORCE(self) -> Signal:
        """Изменение репозитория сил (добавление/удаление)."""
        ...