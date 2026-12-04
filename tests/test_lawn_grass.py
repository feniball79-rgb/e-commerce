import pytest

from ecommerce.lawn_grass import LawnGrass


@pytest.fixture
def lawn_grass_fixt():
    return LawnGrass("Grow", "Natural", 33, 15, "Canada", "30", "Green")


def test_lawn_grass_base_func(lawn_grass_fixt):
    assert lawn_grass_fixt.name == "Grow"
    assert lawn_grass_fixt.description == "Natural"
    assert lawn_grass_fixt.price == 33
    assert lawn_grass_fixt.quantity == 15
    assert lawn_grass_fixt.country == "Canada"
    assert lawn_grass_fixt.germination_period == "30"
    assert lawn_grass_fixt.color == "Green"
