import pytest
from pricing import discount_for


@pytest.mark.parametrize("amount, expected", [
    (0, 0), (199, 0), (200, 10), (250, 10),
])
def test_discount(amount, expected):
    assert discount_for(amount) == expected
