import pytest

from ecommerce.category import Category
from ecommerce.lawn_grass import LawnGrass
from ecommerce.product import Product
from ecommerce.smartphone import Smartphone

product1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

prd = Product("Cubic-Rubik", "brain-braker", 10.00, 25)
prd2 = Product("Snake", "brain-braker", 20.00, 60)


@pytest.fixture
def category_fxt():
    counters_before = (Category.category_count, Category.product_count)
    category = Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
        [product1, product2, product3],
    )
    category.counters_before = counters_before
    return category


@pytest.fixture
def category_fxt_2():
    return Category("Toys", "games", [prd, prd2])


def test_category_init(category_fxt):
    cat_before, prod_before = category_fxt.counters_before
    assert Category.category_count == cat_before + 1
    assert Category.product_count == prod_before + 3
    assert category_fxt.name == "Смартфоны"

    # splitlines() возвращает список строк — по нему видно и количество товаров,
    # и формат каждого. Проверка in ловит точный шаблон «Название, цена руб. Остаток: N шт.
    products_str = category_fxt.products
    assert len(products_str.splitlines()) == 3  # три товара = три строки
    assert "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт." in products_str
    assert products_str.endswith("\n")  # шаблон требует \n в конце


def test_price_setter(capsys):
    """capsys — штатная фикстура pytest для перехвата print-вывода:"""
    p = Product("TV", "телевизор", 50000.0, 2)
    capsys.readouterr()  # сбрасываем вывод создания — строку миксина
    p.price = -100
    captured = capsys.readouterr()
    assert captured.out == "Цена не должна быть нулевая или отрицательная\n"
    assert p.price == 50000.0  # цена НЕ изменилась — главное требование
    p.price = 60000.0
    assert p.price == 60000.0


def test_add_product(category_fxt):
    """add_product добавляет товар и увеличивает счётчик продуктов"""
    cat_before, prod_before = category_fxt.counters_before
    new_product = Product("Наушники", "беспроводные", 15000.0, 7)

    category_fxt.add_product(new_product)

    assert Category.product_count == prod_before + 4  # было 3, стало 4
    assert "Наушники, 15000.0 руб. Остаток: 7 шт." in category_fxt.products


def test_category_str(category_fxt):
    """__str__ показывает сумму количеств всех товаров категории"""
    assert str(category_fxt) == "Смартфоны, количество продуктов: 27 шт."


def test_products_getter_uses_product_str(category_fxt):
    lines = category_fxt.products.strip().split("\n")
    assert lines[0] == "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт."


def test_isinstance_class_to_add():
    """Тест проверки логики сложения классов в __add__ методе в род.классе Product"""
    ddd = Smartphone("Sony", "old school", 200, 18, 69.0, "Walkmann", 2, "gold")
    ttt = Smartphone("Nokia", "old school", 100, 50, 58.6, "3310", 512, "red")
    fff = LawnGrass("Grow", "Natural", 33, 15, "Canada", "30", "Green")
    assert ddd + ttt == 8600
    with pytest.raises(TypeError):
        fff + ddd


def test_middle_price(category_fxt_2):
    """Проверка функции вычисления средней цены в категории товара"""
    assert category_fxt_2.middle_price() == 15.0


def test_middle_price_empty():
    """Пустая категория возвращает 0"""
    empty_category = Category("Пустая", "нет товаров", [])
    assert empty_category.middle_price() == 0
