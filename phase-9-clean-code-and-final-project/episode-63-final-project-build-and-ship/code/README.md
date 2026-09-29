# Capsule Café v1.0

A terminal ordering system for a café, built during the *Python in a Capsule* course.

## Run

    python app.py

## Test

    pip install pytest
    pytest

## Features

- menu loaded from `menu.json` (drinks with sizes, items with stock)
- customers with loyalty points (50+ points = 10% off)
- orders saved to `orders.json`, daily report in `report.csv`
- never crashes on bad input
