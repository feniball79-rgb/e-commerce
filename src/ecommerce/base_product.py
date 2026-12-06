from abc import ABC, abstractmethod
from typing import Any, Self


class BaseProduct(ABC):
    """Базовый абстрактный класс"""

    @classmethod
    @abstractmethod
    def new_product(cls, *args: Any, **kwargs: Any) -> Self:
        pass  # pragma: no cover
