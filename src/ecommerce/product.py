from typing import Any

from ecommerce.base_product import BaseProduct
from ecommerce.log_mixin import LogMixin


class Product(BaseProduct, LogMixin):

    def __init__(
        self, name: str | None = None, description: str | None = None, price: float = 0.0, quantity: int = 0
    ) -> None:
        if quantity <= 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity
        super().__init__()

    @classmethod
    def new_product(cls, product_data: dict[str, Any]) -> "Product":
        return cls(
            name=product_data.get("name"),
            description=product_data.get("description"),
            price=product_data.get("price", 0.0),
            quantity=product_data.get("quantity", 0),
        )

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        else:
            self.__price = new_price

    def __str__(self) -> str:
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "Product") -> float | Any:
        if type(other) is type(self):
            sum_price = self.price * self.quantity
            sum_quant = other.price * other.quantity
            res = sum_price + sum_quant
            return res
        else:
            raise TypeError


# if __name__ == "__main__":
#
#     aaa = {"name": "otto", "description": "burger", "price": 10, "quantity": 11}
#     bbb = {"name": "baltika", "description": "beer", "price": 20, "quantity": 22}
#
#     fff = Product.new_product(aaa)
#     ooo = Product.new_product(bbb)
#
#     # проверка работы исключения при quantity = 0
#     eee = Product("baltika", "beer",  0,  0)
#     print(eee)

# print()
# print(fff.name)
# print(fff.description)
# print(fff.price)
# print(fff.quantity)
# print()
# print(fff)
# print(ooo)
# print()
# print(fff + ooo)

## ********************************************************

# # проверка @price.setter
# print()
# fff.price = 55.83
# print(fff.price)
# fff.quantity = 8
# print(fff.quantity)

## *********************************************
