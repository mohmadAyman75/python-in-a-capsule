# pip install rich   (inside your .venv)
from rich.console import Console
from rich.table import Table

table = Table(title="Capsule Café")
table.add_column("Item")
table.add_column("Price", justify="right")
for item, price in {"Latte": 60, "Mocha": 65, "Cookie": 30}.items():
    table.add_row(item, f"{price} EGP")

Console().print(table)
