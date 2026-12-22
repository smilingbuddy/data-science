def to_float(text):
    try:
        return float(str(text).replace(",", "").strip())
    except ValueError:
        return None

def clean_rows(rows):
    """Return (good, bad): cleaned rows and the line numbers skipped."""
    good, bad = [], []
    for line_no, r in enumerate(rows, start=2):
        amount = to_float(r["amount"])
        if amount is None or amount < 0:
            bad.append(line_no)
            continue
        good.append({"date": r["date"].strip(),
                     "branch": r["branch"].strip().title(),
                     "product": r["product"].strip().title(),
                     "amount": amount})
    return good, bad