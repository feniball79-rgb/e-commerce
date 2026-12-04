from typing import Any

from ecommerce.category import Category
from ecommerce.product import Product


class LawnGrass(Product):
    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: str,
        color: str,
    ) -> None:
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color


# if __name__ == "__main__":
#     lwgs = LawnGrass("Grow", "Natural", 33, 15, "Canada", "30", "Green")
#
#     print(lwgs.name)
#     print(lwgs.description)
#     print(lwgs.price)
#     print(lwgs.quantity)
#
#     print(lwgs.country)
#     print(lwgs.germination_period)
#     print(lwgs.color)
#
#     print(isinstance(lwgs, Product))
#     print(issubclass(Category, Product))
#     print(issubclass(LawnGrass, Product))
#
#     qqq = {"name": "timbo", "description": "ball", "price": 20, "quantity": 5}
#     add_prd = LawnGrass.new_product(qqq)
#     print(add_prd.price)
