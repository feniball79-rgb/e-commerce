import pytest

from ecommerce.base_product import BaseProduct
from ecommerce.product import Product


def test_base_product_cannot_be_instantiated():
    """Абстрактный класс нельзя создать напрямую"""
    with pytest.raises(TypeError):
        BaseProduct()


def test_product_is_subclass_of_base():
    """Product (и его наследники) реализуют абстрактный контракт"""
    assert issubclass(Product, BaseProduct)
    p = Product("TV", "телевизор", 50000.0, 2)
    assert isinstance(p, BaseProduct)
