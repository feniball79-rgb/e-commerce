"""Выводит в консоль инфо по шаблону: Product('Продукт1', 'Описание продукта', 1200, 10)"""


class LogMixin:
    name: str | None
    description: str | None
    price: float
    quantity: int

    def __init__(self) -> None:
        print(repr(self))

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.name}, {self.description}, {self.price}, {self.quantity})"
