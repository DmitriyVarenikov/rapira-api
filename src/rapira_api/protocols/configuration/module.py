from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from pathlib import Path

class ModuleConfig(Protocol):
    """Конфигурация модуля"""

    @property
    def name(self) -> str:
        """Имя модуля"""
        ...

    @property
    def base_directory(self) -> "Path":
        r"""Базовая директория модуля с исходным кодом
        
        ..RAPIRA\\modules\\<module_name>
        """
        ...

    @property
    def local_directory(self) -> "Path":
        r"""Локальная директория модуля для сохранения данных
        
        C:\\Users\\<user>\\AppData\\Roaming\\RAPIRA\\modules_data\\<module_name>
        """
        ...
    
    @property
    def log_directory(self) -> "Path":
        r"""Директория для сохранения логов
        
        C:\\Users\\<user>\\AppData\\Roaming\\RAPIRA\\modules_data\\<module_name>\\logs
        """
        ...