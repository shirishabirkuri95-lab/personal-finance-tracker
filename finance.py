import csv, json, os
from collections import defaultdict

def load_csv(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    records = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                if not row.get('amount') or not row.get('category'):
                    continue
                row['amount'] = float(row['amount'])
                records.append(row)
            except ValueError:
                continue
    return records

def load_json(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    records = []
    for r in data:
        try:
            if 'amount' not in r or 'category' not in r:
                continue
            r['amount'] = float(r['amount'])
            records.append(r)
        except (ValueError, TypeError):
            continue
    return records

def filter_and_summarize(records):
    filtered = [r for r in records if r['amount'] > 0]
    by_category = defaultdict(float)
    by_month = defaultdict(float)
    total_income = 0
    total_expense = 0
    for r in filtered:
        cat = r.get('category', 'Unknown')
        amt = r['amount']
        typ = r.get('type', 'expense').lower()
        by_category[cat] += amt
        month = r.get('date', '2026-01-01')[:7]
        by_month[month] += amt
        if typ == 'income':
            total_income += amt
        else:
            total_expense += amt
    return {
        "total_records": len(records),
        "filtered_records": len(filtered),
        "total_income": round(total_income, 2),
        "total_expense": round(total_expense, 2),
        "balance": round(total_income - total_expense, 2),
        "by_category": dict(by_category),
        "by_month": dict(by_month)
    }
