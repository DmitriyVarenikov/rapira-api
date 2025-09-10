from typing import Protocol, runtime_checkable, TYPE_CHECKING

from rapira_api.protocols.infrastructure import SystemDimension, WidgetProvider

if TYPE_CHECKING:
    from logging import Logger
    from PySide6.QtCore import QObject # type: ignore
    from rapira_api.protocols.database import RepositoryManager
    from rapira_api.protocols.configuration import ModuleConfig
    from rapira_api.protocols.infrastructure import ContextMenuFactory

@runtime_checkable
class IntegrableComponent(SystemDimension, WidgetProvider, Protocol):
    """Интегрируемый компонент"""
    ...

class PlatformAPI(Protocol):
    """Контракт взаимодействия расчётного модуля с платформой RAPIRA.

        Объект `PlatformAPI` передаётся в функцию `initialize_module(api)`,
        которая является точкой входа модуля. Предоставляет модулю доступ к:

        • Интеграции пользовательского интерфейса модуля в основное окно платформы (`integrate_ui`).
        • Подключению к менеджеру репозиториев доменных объектов (`repository_manager`).
        • Логгерам:
            - `logger` — технические логи модуля.
            - `ui_logger` — сообщения для пользователя в UI.
        • Конфигурации модуля.
        • Родительскому виджету (`parent`) для корректного создания Qt-компонентов.
        • Фабрике контекстного меню (`context_menu_factory`)

        Примечание:
            Это протокол (интерфейс) — конкретная реализация создаётся и
            передаётся платформой. Модуль не должен сам создавать экземпляры этого API.
    """

    @property
    def ui_logger(self) -> "Logger":
        """User-facing logger.

        Предназначен для вывода в UI сообщений, адресованных пользователю.
        Не используется для технических или отладочных логов.

        Рекомендация:
            Использовать только при необходимости явно уведомить пользователя
            о важном событии. Избыточный вывод приведёт к захламлению
            информационного окна.
        """
        ...

    @property
    def logger(self) -> "Logger": 
        r"""Технический логгер модуля.

        Логи сохраняются локально в директорию пользователя:
            C:\\Users\\<user>\\AppData\\Roaming\\RAPIRA\\modules_data\\<module_name>\\logs\\log.log

        Предназначен для записи технической и отладочной информации,
        относящейся к работе конкретного модуля.
        """
        ...

    @property
    def repository_manager(self) -> "RepositoryManager":
        """Менеджер репозиториев доменных объектов"""
        ...

    @property
    def module_config(self) -> "ModuleConfig":
        """Конфигурация модуля"""
        ...

    @property
    def parent(self) -> "QObject":
        """Родительский Qt-объект для создания/владения UI-компонентами."""
        ...
        
    @property
    def context_menu_factory(self) -> "ContextMenuFactory":
        """Фабрика контекстного меню платформы с предустановленными иконками и стилем."""
        ...


    def integrate_ui(self, obj: IntegrableComponent) -> None:
        """Интегрирует компонент модуля в UI платформы.

        Объект должен реализовывать интерфейсы `SystemDimension` и `WidgetProvider`.
        """
        ...



