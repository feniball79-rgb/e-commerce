from ecommerce.product import Product


class Smartphone(Product):
    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: float,
        model: str,
        memory: float,
        color: str,
    ) -> None:
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


# if __name__ == "__main__":
#     smrt = Smartphone("Nokia", "old school", 100, 50, 58.6, "3310", 512, "red")
#
#     smrt_2 = Smartphone("Sony", "old school", 200, 18, 69.0, "Walkmann", 2, "gold")
#
#     print(smrt.name)
#     print(smrt.description)
#     print(smrt.price)
#     print(smrt.quantity)
#
#     print(smrt.efficiency)
#     print(smrt.model)
#     print(smrt.memory)
#     print(smrt.color)
#     print()
#     print(smrt + smrt_2)
