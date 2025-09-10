## RAPIRA API

RAPIRA API — библиотека типизированных интерфейсов и вспомогательных классов для интеграции внешних модулей инженерных расчётов с платформой RAPIRA без зависимости от её внутренних реализаций.

### Возможности

- **PlatformAPI** — интеграция модуля в платформу (доступ к БД, конфигурации, логированию, UI).
- **Инфраструктурные интерфейсы** — `SystemDimension`, `WidgetProvider`, `ContextMenuFactory`.
- **Доменные интерфейсы** — `Isotropic`, `Fastener`, `Force`.
- **Слой работы с БД** — менеджер, репозитории, фильтры, нотификаторы.
- **Общие типы/Enums** — `MeasurementSystemEnum`, `KeysAction` и др.

### Установка

Пакет не опубликован в публичном PyPI.
Для установки запросите у разработчика актуальный `.whl`-файл или используйте корпоративный PyPI.

Пример установки из локального файла:

```bash
pip install ../rapira_api-1.0.0-py3-none-any.whl
```

### Совместимость

- Python ≥ 3.8
- GUI-примеры используют `PySide6`

## Быстрый старт

```python
from rapira_api.protocols.platform_api import PlatformAPI, IntegrableComponent
from rapira_api.types import MeasurementSystemEnum
from PySide6.QtWidgets import QWidget

class MyUI(IntegrableComponent):
    def get_widget(self) -> QWidget:
        return QWidget()

    def set_dimension(self, dimension: MeasurementSystemEnum):
        pass

def initialize_module(api: PlatformAPI):
    ui = MyUI()
    api.integrate_ui(ui)
    api.logger.info("Module initialized")
```

## Документация

Руководство по разработке модулей

## Авторы

Varenikov Dmitry
