import csv, json, random
from datetime import datetime, timedelta

categories = ['Food','Rent','Salary','Travel','Shopping','Health','Entertainment']
types = ['income','expense']
records = []
start = datetime(2026,1,1)
for i in range(65000):
    date = start + timedelta(days=random.randint(0, 300))
    typ = random.choice(types)
    records.append({
        "id": i+1,
        "date": date.strftime("%Y-%m-%d"),
        "category": random.choice(categories),
        "type": typ,
        "amount": round(random.uniform(10, 5000), 2),
        "description": f"Transaction {i+1}"
    })

with open('data/transactions.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=records[0].keys())
    w.writeheader()
    w.writerows(records)

with open('data/transactions.json','w') as f:
    json.dump(records, f, indent=2)

print("65000 records generated!")
