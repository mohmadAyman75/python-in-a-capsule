import pytest

from models import Customer, Drink, MenuItem, Order


def test_drink_sizes():
    latte = Drink("Latte", 60)
    assert latte.unit_price("S") == 60
    assert latte.unit_price("L") == 80


def test_cannot_oversell():
    cake = MenuItem("Cheesecake", 85, stock=1)
    with pytest.raises(ValueError):
        cake.sell(2)


def test_loyal_customer_gets_discount():
    sara = Customer("Sara", points=50)
    order = Order(sara)
    order.add(Drink("Latte", 60), qty=2, size="M")
    assert order.subtotal() == 140
    assert order.total() == 126
