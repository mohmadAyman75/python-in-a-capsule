import pytest
from pricing import discount_for, parse_national_id


def test_discount_big_order():
    assert discount_for(250) == 10


def test_no_discount_small_order():
    assert discount_for(50) == 0


def test_birth_year():
    assert parse_national_id("29812251234567") == 1998


def test_bad_id_raises():
    with pytest.raises(ValueError):
        parse_national_id("123")
