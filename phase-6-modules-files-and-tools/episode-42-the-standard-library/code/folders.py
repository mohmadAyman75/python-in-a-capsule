from pathlib import Path

folder = Path("receipts")
folder.mkdir(exist_ok=True)
(folder / "r1.txt").write_text("Latte x2")
(folder / "r2.txt").write_text("Tea x1")

for f in sorted(folder.glob("*.txt")):
    print(f.name, "→", f.read_text())
