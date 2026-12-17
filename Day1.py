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
    reader = csv.reader(f)
    header = next(reader)
    rows = list(reader)
print(header)
print(rows[0], rows[1], rows[2], rows[3])