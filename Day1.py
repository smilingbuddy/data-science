#hello.py: my first script
import csv


shop = "Didi ko Chiya Pasal"
cups = 120
price = 30

print("Namaste, data!")
print(shop, "earned Rs", cups + price)

a = 10
a **= a
print("The value of a is:", a)

import csv
with open("customers.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    header = next(reader)
    rows = list(reader)
print(header)
print(rows[0], rows[1], rows[2])

import csv
from pathlib import Path

summary = [
    {"branch": "Baneshwor", "total": 12500, "rows": 3},
    {"branch": "Lalitpur",  "total": 8100,  "rows": 2},
]
out = Path("reports") / "customers_summary.csv"
out.parent.mkdir(parents=True, exist_ok=True)
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["branch", "total", "rows"])
    w.writeheader()
    w.writerows(summary)
print(out.read_text(encoding="utf-8"))

with open("reports/customers_summary.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
print(rows[0], rows[1])