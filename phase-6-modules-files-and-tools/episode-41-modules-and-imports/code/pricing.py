"""Capsule Café pricing helpers."""
TAX = 14

def with_tax(price):
    return round(price * (100 + TAX) / 100, 2)

def discount(price, percent):
    return price * (100 - percent) / 100
