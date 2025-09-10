<h2>Оглавление</h2>
<ul style="list-style-type: none; padding-left: 0;">
  <li><a href="#1-введение">1. Введение</a></li>
  <li><a href="#2-установка">2. Установка</a></li>
  <li><a href="#3-архитектура-и-основные-понятия">3. Архитектура и основные понятия</a></li>
  <ul style="list-style-type: none; padding-left: 20px;">
    <li><a href="#31-главная-точка-интеграции--platformapi">3.1 Главная точка интеграции — PlatformAPI</a></li>
    <li><a href="#32-ui-контракт--integrablecomponent">3.2 UI-контракт — IntegrableComponent</a></li>
    <li><a href="#33-конфигурация--moduleconfig">3.3 Конфигурация — ModuleConfig</a></li>
    <li><a href="#34-менеджер-репозиториев--repositorymanager">3.4 Менеджер репозиториев — RepositoryManager</a></li>
    <ul style="list-style-type: none; padding-left: 20px;">
      <li><a href="#341-фильтры-объектов--objectfilter">3.4.1 Фильтры объектов — ObjectFilter</a></li>
      <li><a href="#342-нотификатор-бд--databasenotifier">3.4.2 Нотификатор БД — DataBaseNotifier</a></li>
    </ul>
    <li><a href="#35-доменные-протоколы">3.5 Доменные протоколы</a></li>
    <ul style="list-style-type: none; padding-left: 20px;">
      <li><a href="#351-isotropic">3.5.1 Isotropic</a></li>
      <li><a href="#352-fastener">3.5.2 Fastener</a></li>
      <li><a href="#353-force">3.5.3 Force</a></li>
    </ul>
    <li><a href="#36-фабрика-контекстного-меню">3.6 Фабрика контекстного меню</a></li>
    <ul style="list-style-type: none; padding-left: 20px;">
      <li><a href="#361-contextmenufactory">3.6.1 ContextMenuFactory</a></li>
    </ul>
    <li><a href="#37-типы-и-перечисления">3.7 Типы и перечисления</a></li>
  </ul>
  <li><a href="#4-требования-к-модулю">4. Требования к модулю</a></li>
  <li><a href="#5-требования-к-интеграции-расчетного-модуля-в-rapira">5. Требования к интеграции расчётного модуля в RAPIRA</a></li>
  <ul style="list-style-type: none; padding-left: 20px;">
    <li><a href="#51-формат-applicationjson">5.1 Формат application.json</a></li>
    <li><a href="#52-пример-applicationjson">5.2 Пример application.json</a></li>
  </ul>
</ul>



# RAPIRA API — Руководство по разработке модулей

## **1 Введение**

**RAPIRA API** — библиотека типизированных интерфейсов и вспомогательных классов для интеграции внешних расчётных модулей с платформой RAPIRA без зависимости от её внутренних реализаций.
Документ предназначен для разработчиков модулей: описывает контракты, базовые сценарии и лучшие практики.

## **2 Установка**

Пакет не опубликован в публичном PyPI.
Для установки запросите у разработчика актуальный .whl-файл или используйте корпоративный PyPI.

Пример установки из локального файла:

```bash
pip install ../rapira_api-1.0.0-py3-none-any.whl
```

<div style="page-break-before: always;"></div>

## **3 Архитектура и основные понятия**

### **3.1 Главная точка интеграции — PlatformAPI**

**PlatformAPI** передаётся в функцию входа модуля **initialize_module(api)**.

- интеграцию UI: **integrate_ui(component: IntegrableComponent) -> None**;
- фабрика контестного меню: **context_menu_factory -> ContextMenuFactory**;
- доступ к репозиториям доменных объектов: **repository_manager: RepositoryManager**;
- конфигурацию: **module_config: ModuleConfig**;
- логгеры: **logger** (технический), **ui_logger** (сообщения пользователю);
- родителя для **Qt**-объектов: **parent: QObject**.

Минимальный пример:

```python
from rapira_api.protocols.platform_api import PlatformAPI, IntegrableComponent
from rapira_api.types import MeasurementSystemEnum
from PySide6.QtWidgets import QWidget

class MyUI(IntegrableComponent):
    def get_widget(self) -> QWidget:
        return QWidget()
    def set_dimension(self, dimension: MeasurementSystemEnum) -> None:
        pass

def initialize_module(api: PlatformAPI) -> None:
    ui = MyUI()
    api.integrate_ui(ui)
    api.logger.info("Модуль инициализирован")
```

**Замечания по логгерам**

- **logger** — для технических/отладочных сообщений. Логи пишутся в каталог модуля (см. ModuleConfig.log_directory).
- **ui_logger** — user-facing. Использовать только для важных уведомлений, иначе засорите окно сообщений.

### **3.2 UI-контракт — IntegrableComponent**

**IntegrableComponent = SystemDimension + WidgetProvider**.

- **SystemDimension.set_dimension(d: MeasurementSystemEnum)** — модуль должен реагировать на смену системы единиц (например, N ↔ KGS).
- **WidgetProvider.get_widget() -> QWidget** — корневой виджет модуля для встраивания в UI платформы.

<div style="page-break-before: always;"></div>

### **3.3 Конфигурация — ModuleConfig**

Доступна через **api.module_config**.

Свойства:

- **name: str** — имя модуля.
- **base_directory: Path** — директория исходного кода модуля, например:
  ..\RAPIRA\modules\MODULE_NAME
- **local_directory: Path** — локальное хранилище данных модуля, например:
  C:\Users\USER\AppData\Roaming\RAPIRA\modules_data\MODULE_NAME
- **log_directory: Path** — каталог логов, например:
  C:\Users\USER\AppData\Roaming\RAPIRA\modules_data\MODULE_NAME\logs

*Примечание: пути платформозависимы и задаются реализацией платформы.*

### **3.4 Менеджер репозиториев — RepositoryManager**

Доступ: **api.repository_manager**.

Свойства:

- **materials: RepositoryMaterial** — репозиторий материалов (изотропные).
- **fasteners: RepositoryFasteners** — репозиторий крепежа.
- **forces: RepositoryForces** — репозиторий нагрузок.
- **notifier: DataBaseNotifier** — сигналы об изменениях добавление/удаление (без полезной нагрузки).

Гарантируется всеми репозиториями (T ∈ {Isotropic, Fastener, Force}):

- **get(name: str | list[str] | tuple[str, ...]) -> T | tuple[T, ...] | None** - 
  Получить объект по имени или несколько по списку имён.
- **get_all() -> tuple[T, ...]** — все объекты.
- **get_names(object_filter: ObjectFilter[T] | None = None) -> tuple[str, ...]** — имена (с опциональной фильтрацией).
- **get_count() -> int** — количество объектов.
- **is_obj(obj_name: str) -> bool** — наличие по имени.

Пример:

```python
# Все имена материалов
names = api.repository_manager.materials.get_names()

# Один крепёж по имени
bolt = api.repository_manager.fasteners.get("M12 Bolt")

# Проверка наличия нагрузки
exists = api.repository_manager.forces.is_obj("WindLoad")

```

#### **3.4.1 Фильтры объектов — ObjectFilter[T]**

Интерфейс фильтрации (контракт):

```python
class ObjectFilter(Generic[T], Protocol):
    def filter(self, objs: tuple[T, ...]) -> tuple[T, ...]: ...
```

Пример фильтра для крепежа с заданной характеристикой:

```python
from rapira_api.protocols.database import ObjectFilter
from rapira_api.protocols.domain import Fastener

# Явная реализация контракта через наследование от Protocol
class HasShearLoadFilter(ObjectFilter[Fastener]):
    def filter(self, objs: tuple[Fastener, ...]) -> tuple[Fastener, ...]:
        return tuple(o for o in objs if o.shear_loads is not None)

names = api.repository_manager.fasteners.get_names(HasShearLoadFilter())

# Неявная реализация контракта — без наследования (структурная типизация)
class HasShearLoadFilterImplicit:
    def filter(self, objs: tuple[Fastener, ...]) -> tuple[Fastener, ...]:
        return tuple(o for o in objs if o.shear_loads is not None)

names = api.repository_manager.fasteners.get_names(HasShearLoadFilterImplicit())
```

#### **3.4.2 Нотификатор БД — DataBaseNotifier**

Сигналы сообщают только факт изменения (репозиториев). Подписка — слот без аргументов.

- **S_FASTENER** — изменился репозиторий крепежа (добавление/удаление).
- **S_ISOTROPIC** — изменился репозиторий материалов.
- **S_FORCE** — изменился репозиторий нагрузок.

<div style="page-break-before: always;"></div>

Пример

```python
from PySide6.QtWidgets import QWidget

class Form(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        ...

    def update_materials(self, names: tuple[str, ...]) -> None:
        # обновление UI на основе списка материалов
        ...

class Controller:
    def __init__(self, form: Form, repository_manager: RepositoryManager):
        self._form = form
        self._repository_materials = repository_manager.materials
        self._notifier = repository_manager.notifier

        # Подписка на событие изменения репозитория материалов
        self._notifier.S_ISOTROPIC.connect(self._on_repository_changed)

    def _on_repository_changed(self) -> None:
        names = self._repository_materials.get_names()
        self._form.update_materials(names)
```

### **3.5 Доменные протоколы**

* **Isotropic** — изотропный материал.
* **Fastener** — крепеж.
* **Force** — итерируемый набор компонентов сил/моментов. Компоненты как кортежи: px, py, pz, mx, my, mz (каждый — tuple[float, ...]).

Значения физико-механических характеристик доменных объектов всегда соответствуют текущей системы измерений, установленной в настройках платформы

#### **3.5.1 Isotropic**

Свойства:

- **name: str** — имя материала.
- **type_name: str** — тип материала (сталь, алюминий, титан и т.д.).
- **brand: str** — марка (например, 30ХГСА).
- **type_of_processing: str** — тип термообработки (например, Т, Т2, отжиг).
- **product_type: str** — тип полуфабриката (например, лист, плита, профиль).
- **nd: str** — обозначение стандарта (ГОСТ, ОСТ, ТУ и т.д.).
- **fiber_direction: str** — направление волокон относительно прокатки (д, п).
- **ultimate_stress: float** — предел прочности при растяжении.
- **yield_stress: float** — предел текучести при растяжении.
- **compressive_yield_stress: float** — предел текучести при сжатии; если отсутствует — возвращает **yield_stress**.
- **elastic_stress: float** — предел пропорциональности при растяжении.
- **compressive_elastic_stress: float** — предел пропорциональности при сжатии; если отсутствует — возвращает **elastic_stress**.
- **elastic_modulus: float** — модуль упругости при растяжении.
- **compressive_elastic_modulus: float** — модуль упругости при сжатии; если отсутствует — возвращает **elastic_modulus**.
- **shear_modulus: float** — модуль сдвига.
- **d: Optional[float]** — относительное удлинение при растяжении (может отсутствовать).
- **poisson_ratio: float** — коэффициент Пуассона.
- **density: Optional[float]** — плотность материала (может отсутствовать).
- **dimension: MeasurementSystemEnum** — текущая система измерений.

#### **3.5.2 Fastener**

Свойства:

- **name: str** — имя крепежа.
- **type_name: str** — тип крепежа (например, Болт, Винт, Заклёпка).
- **standard_designation: str** — обозначение стандарта.
- **standard_name: str** — наименование стандарта.
- **standard_loads: str** — обозначение стандарта нагрузок.
- **material_name: str** — название материала.
- **elastic_modulus: float** — модуль упругости.
- **diameter: float** — диаметр.
- **length: str** — длина.
- **ultimate_load: Optional[float]** — разрушающая нагрузка на отрыв (может отсутствовать).
- **shear_loads: Optional[float]** — разрушающая нагрузка на срез (может отсутствовать).
- **dimension: MeasurementSystemEnum** — текущая система измерений.

**Особенности**:
Чтобы избежать ошибок из-за значений None в расчётах, рекомендуется применять фильтрацию через **ObjectFilter**.

#### **3.5.3 Force**

Свойства:

- **name: str** — имя набора нагрузок.
- **dimension: MeasurementSystemEnum** — текущая система измерений.
- **px: tuple[float, ...]** — набор сил по X.
- **py: tuple[float, ...]** — набор сил по Y.
- **pz: tuple[float, ...]** — набор сил по Z.
- **mx: tuple[float, ...]** — набор моментов относительно X.
- **my: tuple[float, ...]** — набор моментов относительно Y.
- **mz: tuple[float, ...]** — набор моментов относительно Z.

**Объект итерируемый**: перебор возвращает кортежи из шести значений
(px_i, py_i, pz_i, mx_i, my_i, mz_i)

```python
force: Force = api.repository_manager.forces.get("test")

# итерирование по наборам компонент
for px, py, pz, mx, my, mz in force:
    process(px, py, pz, mx, my, mz)

# количество записей
n = len(force)

# доступ к отдельным осям
px_all = force.px
```

### **3.6 Фабрика контекстного меню**

Доступна через **api.context_menu_factory**.
**api.context_menu_factory** — свойство, возвращающее объект, реализующий протокол **ContextMenuFactory**.

Фабрика создаёт контекстное меню с предустановленными иконками платформы, фирменным стилем (тёмная тема) и привязкой жизненного цикла к api.parent.
Для каждого ключа из словаря действий (KeysAction) назначается соответствующая иконка и callback, переданный разработчиком.

#### **3.6.1 ContextMenuFactory**

Метод:

- **create_context_menu(action: dict[KeysAction, Callable]) -> QMenu** — создаёт готовое к показу контекстное меню.

Параметры:

- **action** — словарь, где: ключ — элемент перечисления **KeysAction** (например, **KeysAction.ADD**, **KeysAction.OPEN**);
- **значение** — функция-обработчик (**Callable[[], None]**), вызываемая при выборе соответствующего пункта меню.

Возвращает: Объект **QMenu** с предустановленными иконками для известных ключей, подключёнными обработчиками и фирменным стилем платформы.

<div style="page-break-before: always;"></div>

Построение стандартного меню с иконками платформы:

```python
from typing import TYPE_CHECKING, Callable, Optional

from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt, Slot, QPoint
from rapira_api.types import KeysAction, MeasurementSystemEnum

if TYPE_CHECKING:
    from rapira_api.protocols.infrastructure import ContextMenuFactory
    from PySide6.QtWidgets import QMenu, QTreeWidgetItem


class ExampleUI(QWidget):
    def __init__(self, context_menu_factory: "ContextMenuFactory", parent=None):
        super().__init__(parent)
        self._ui = Ui_Form()
        self._ui.setupUi(self)
        self._context_menu_factory = context_menu_factory
        self._ui.treeWidget.setContextMenuPolicy(Qt.CustomContextMenu)
        self._ui.treeWidget.customContextMenuRequested.connect(
            self._create_context_menu)

    @Slot(QPoint)
    def _create_context_menu(self, position: QPoint) -> None:
        item: Optional["QTreeWidgetItem"] = self._ui.treeWidget.itemAt(position)
        if item is None:
            return
        selected_item_name = item.text(0)
        actions: dict[KeysAction, Callable[[], None]] = {
            KeysAction.ADD:  (lambda: print(f"ADD: {selected_item_name}")),
            KeysAction.OPEN: (lambda: print(f"OPEN: {selected_item_name}")),
        }

        menu: "QMenu" = self._context_menu_factory.create_context_menu(actions)
        menu.exec(self._ui.treeWidget.viewport().mapToGlobal(position))

    # Неявная реализация IntegrableComponent:
    # - WidgetProvider.get_widget()
    # - SystemDimension.set_dimension(...)
    def get_widget(self) -> QWidget:
        return self

    def set_dimension(self, dimension: MeasurementSystemEnum) -> None:
        # Реакция на смену единиц измерения
        pass

def initialize_module(api: PlatformAPI) -> None:
    ui = ExampleUI(api.context_menu_factory, api.parent)
    api.integrate_ui(ui)
```

### **3.7 Типы и перечисления**

- **MeasurementSystemEnum**: N, KGS — система единиц платформы.
- **UserObjectsEnum**: ISOTROPIC, FORCE, FASTENER — типы пользовательских объектов.
- **KeysAction**: ADD, OPEN, DELETE, CREATE, SAVE, LOAD, INFO — типовые действия UI.

## **4 Требования к модулю**

Объявите функцию **initialize_module(api: PlatformAPI) -> None** — платформа вызывает её при загрузке модуля.

Компонент, передаваемый в **integrate_ui**, обязан реализовывать **IntegrableComponent
(SystemDimension + WidgetProvider)**.

Минимальный рабочий пример модуля

```python
from rapira_api.protocols.platform_api import PlatformAPI, IntegrableComponent
from rapira_api.types import MeasurementSystemEnum, KeysAction
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import QPoint

class ExampleUI(IntegrableComponent):
    def __init__(self):
        self._root = QWidget()

    def get_widget(self) -> QWidget:
        return self._root

    def set_dimension(self, dimension: MeasurementSystemEnum) -> None:
        # Реакция на смену единиц измерения
        pass

def initialize_module(api: PlatformAPI) -> None:
    ui = ExampleUI()
    api.integrate_ui(ui)
    api.logger.info("Модуль запущен")
    cnt = api.repository_manager.materials.get_count()
    api.logger.info(f"Материалов в БД: {cnt}")
    menu = api.build_context_menu({
        KeysAction.INFO: lambda: api.ui_logger.info("Информация"),
    })
    menu.popup(ui.get_widget().mapToGlobal(QPoint(0, 0)))

```

<div style="page-break-before: always;"></div>

## **5. Требования к интеграции расчетного модуля в RAPIRA**

Все расчётные модули размещаются в папке **RAPIRA\modules** в отдельной директории с уникальным именем.

Директория модуля должна быть полноценным Python-пакетом — в корне обязателен файл `__init__.py` (может быть пустым). Это гарантирует корректный импорт при динамической загрузке.

В корне директории модуля обязательно должны находиться:

- `__init__.py` — пакетный файл;
- **application.json** — метаданные модуля;
- **module.py** — точка входа, содержащая функцию **initialize_module(api: PlatformAPI)**.

Пример структуры расчетного модуля:

```cpp
RAPIRA\
  ├─ modules\
  │   ├─ PanelBuckling\               # Уникальная папка модуля (Python-пакет)
  │   │    ├─ __init__.py             # Обязателен
  │   │    ├─ application.json        # Метаданные
  │   │    ├─ module.py               # Точка входа
  │   │    ├─ calculations.py         # Доп. файлы
  │   │    ├─ ui.py
  │   │    ├─ resource\               # Ресурсы модуля 
  │   │    │    └─ module.svg
  │   │    └─ docs\                   # Документация
  │   │         └─ Описание.docx
```

### **5.1 Формат application.json**

Файл **application.json** — содержит метаданные модуля, используемые платформой для:

- отображения информации в UI;
- создания кнопки запуска с иконкой;
- указания точки входа (executable);
- доступа к документации.

Общее:

- Все пути в метаданных указываются относительно корня пакета модуля (его директории в **RAPIRA\modules\packagename**).
- **name** не обязан совпадать с именем пакета. Имя пакета — это имя директории; **name** показывается в UI.
- **database_access** используется только для **UI** (подсказка пользователю о доступе к пользовательским объектам).
- Все ключи, перечисленные в таблице ниже, обязательны и должны присутствовать в **application.json**.
- **documentation** и **database_access** могут быть пустыми списками.

Структура **application.json**

| Ключ          | Тип            | Обяз. | Назначение (UI/функц.)                                          | Требования/формат                                                                                                                 |
| ------------------- | ------------------- | :---------: | -------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `name`            | string            |   Да   | **UI**: отображаемое имя модуля                           | Уникально в рамках платформы. Не обязано совпадать с именем пакета.                       |
| `description`     | string            |   Да   | **UI**: краткое описание                                        | Коротко формулирует назначение/возможности.                                                                |
| `icon`            | string (path)     |   Да   | **UI**: иконка в меню                                               | Путь относительно корня пакета. Рекомендуется SVG, квадратное, ≥ 256×256.                     |
| `executable`      | string (path)     |   Да   | **функц.**: точка входа                                         | Путь относительно корня пакета. Название`module.py`, обязан содержать `initialize_module(api)`. |
| `version`         | string            |   Да   | **UI**: идентификация версии                                | Формат`X.Y.Z` (SemVer-подобно).                                                                                                      |
| `author`          | string            |   Да   | **UI**: информация об авторе                                 | Имя/организация; формат свободный.                                                                                   |
| `tags`            | array\<string>    |   Да   | **UI**: категоризация                                             | Минимум один тег. Примеры:`"Потеря устойчивости"`, `"Соединения"`.                               |
| `documentation`   | array\<DocObject> |   Да   | **UI**: связанные документы                                  | Может быть пустым списком`[]`. Элементы формата **DocObject** (см. ниже).                              |
| `database_access` | array\<string>    |   Да   | **UI (подсказка)**: какие типы БД используются | Может быть`[]`. Допустимые значения элементов: `"isotropic"`, `"fastener"`, `"force"`.                        |

Структура элемента **documentation (DocObject)**
Объект описывает один документ, доступный из UI.

| Поле | Тип | Обяз. | Описание                                                           | Требования                                                            |
| ---------- | -------- | :---------: | ---------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| `title`  | string |   Да   | Отображаемое имя документа в интерфейсе |                                                                                 |
| `path`   | string |   Да   | Путь к файлу относительно корня пакета    | Поддерживаемые форматы:`PDF`, `DOC`, `DOCX`, `HTML`, `TXT` |

### **5.2 Пример application.json**

```json
{
  "name": "Стрингерная панель",
  "description": "Расчёт несущей способности стрингерной панели",
  "icon": "resource/module.svg",
  "executable": "module.py",
  "version": "1.0.0",
  "author": "Иванов И.И.",
  "tags": ["Потеря устойчивости"],
  "documentation": [
    {
      "title": "Руководство пользователя",
      "path": "docs/Описание.docx"
    }
  ],
  "database_access": ["isotropic", "fastener"]
}
```

Примеры граничных случаев

- Пустые списки (разрешено):

```json
{
  "documentation": [],
  "database_access": []
}
```
