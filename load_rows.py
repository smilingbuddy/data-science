import csv
from pathlib import Path

REQUIRED = {"date", "branch", "product", "amount"}

def load_rows(path):
    """Read a sales CSV into a list of dicts. Raise on a missing file or column."""
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"No CSV at {path.resolve()}")
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError(f"{path.name}: no data rows")
    missing = REQUIRED - set(rows[0])
    if missing:
        raise KeyError(f"{path.name}: missing column(s) {sorted(missing)}")
    return rows