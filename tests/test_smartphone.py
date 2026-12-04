import pytest

from ecommerce.smartphone import Smartphone


@pytest.fixture
def smartphone_fixt():
    return Smartphone("Nokia", "old school", 100, 50, 58.6, "3310", 512, "red")


def test_smartphone_base_edits(smartphone_fixt):
    assert smartphone_fixt.name == "Nokia"
    assert smartphone_fixt.description == "old school"
    assert smartphone_fixt.price == 100
    assert smartphone_fixt.quantity == 50
    assert smartphone_fixt.efficiency == 58.6
    assert smartphone_fixt.model == "3310"
    assert smartphone_fixt.memory == 512
    assert smartphone_fixt.color == "red"
