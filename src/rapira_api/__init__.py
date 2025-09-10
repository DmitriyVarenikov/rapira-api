"""
Rapira API - библиотека протоколов для платформы RAPIRA
"""

__version__ = "0.1.0"

from .protocols import (
    PlatformAPI,
    IntegrableComponent,
    configuration,
    domain,
    database,
    infrastructure,
)
from . import types

__all__ = [
    "PlatformAPI",
    "IntegrableComponent",
    "configuration",
    "domain",
    "database",
    "infrastructure",
    "types",
]