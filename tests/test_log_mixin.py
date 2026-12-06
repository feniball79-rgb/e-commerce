from ecommerce.product import Product


def test_mixin(capsys):
    p = Product("doll", "toy", 14.0, 6)  # создание внутри теста — под перехватом

    captured = capsys.readouterr()
    assert captured.out == "Product(doll, toy, 14.0, 6)\n"
