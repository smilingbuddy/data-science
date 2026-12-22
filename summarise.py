import clean_rows
import load_rows
import csv

def total_by(rows, key):
    totals = {}
    for r in rows:
        totals[r[key]] = totals.get(r[key], 0) + r["amount"]
    return totals

def top_n(rows, key, n=3):
    return sorted(total_by(rows, key).items(),
                  key=lambda kv: kv[1], reverse=True)[:n]

def summarise(rows):
    amounts = [r["amount"] for r in rows]
    return {"rows": len(amounts), "total": sum(amounts),
            "average": round(sum(amounts) / len(amounts), 2),
            "max": max(amounts), "min": min(amounts)}
good, bad = clean_rows(load_rows("data/sales.csv"))
print(summarise(good))
print(top_n(good, "product"))