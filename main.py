import time, json, os
from finance import load_csv, load_json, filter_and_summarize

def main():
    start = time.time()
    os.makedirs('output', exist_ok=True)
    csv_records = load_csv('data/transactions.csv')
    json_records = load_json('data/transactions.json')
    all_records = csv_records + json_records
    summary = filter_and_summarize(all_records)
    end = time.time()
    elapsed = round(end - start, 2)
    summary['processing_time_seconds'] = elapsed
    summary['records_per_second'] = round(len(all_records)/elapsed, 2) if elapsed>0 else 0
    with open('output/summary_audit.json','w') as f:
        json.dump(summary, f, indent=2)
    print(f"Done! Total: {len(all_records)} records in {elapsed}s")
    print(f"Income: {summary['total_income']} | Expense: {summary['total_expense']}")
    print("Audit saved to output/summary_audit.json")

if __name__ == "__main__":
    main()
