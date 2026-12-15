sales = [
    {"date": "2024-01-01", "branch": "A", "product": "a", "amount": 100},
    {"date": "2024-01-02", "branch": "B", "product": "a", "amount": 200},
    {"date": "2024-01-03", "branch": "A", "product": "b", "amount": 300},
    {"date": "2024-01-04", "branch": "B", "product": "b", "amount": 400},
    {"date": "2024-01-05", "branch": "A", "product": "a", "amount": 500},
    {"date": "2024-01-06", "branch": "B", "product": "a", "amount": 600},
]

print('\n-- COUNTIF --')
a_rows = sum(1 for r in sales if r["product"] == "a")
print(f"Product A count: {a_rows}")

print('\n-- SUMIF --')
a_sum = sum(r["amount"] for r in sales if r["product"] == "a")
print(f"Product A sum: {a_sum}")

print('\n-- AVERAGEIF --')
a_average = a_sum / a_rows if a_rows > 0 else 0
print(f"Product A average: {a_average}")


sales = [
    {"date": "2024-01-01", "branch": "KTM", "product": "a", "amount": 100},
    {"date": "2024-01-02", "branch": "KTM", "product": "a", "amount": 200},
    {"date": "2024-01-03", "branch": "JNK", "product": "b", "amount": 300},
    {"date": "2024-01-04", "branch": "KTM", "product": "b", "amount": 400},
    {"date": "2024-01-05", "branch": "JNK", "product": "a", "amount": 500},
    {"date": "2024-01-06", "branch": "JNK", "product": "a", "amount": 600},
]

print('\n-- One-way --')
total = {}
for r in sales:
    b = r["branch"]
    total[b] = total.get(b, 0) + r["amount"]
print(total)

print('\n-- Two-way --')
pivot = {}
for r in sales:
    key = (r["branch"], r["product"])
    pivot[key] = pivot.get(key, 0) + r["amount"]

for (branch, product), amount in pivot.items():
    print(f"{branch:10}, {product:10}, {amount:>6}")
    assert sum(pivot.values()) == 2100

print('\n-- SPLIT --')
d = "2081-01-10"
year, month, day = d.split("-")
print(year, int(month))
monthly = {}
for r in sales:
    m = r["date"][:7]  # Extract month from date
    monthly[m] = monthly.get(m, 0) + r["amount"]
print(monthly)