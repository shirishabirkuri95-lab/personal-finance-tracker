from finance import filter_and_summarize

def test_empty():
    s = filter_and_summarize([])
    assert s['total_records'] == 0

def test_filter_negative():
    s = filter_and_summarize([{'amount': -100, 'category':'Food','type':'expense'}])
    assert s['filtered_records'] == 0

def test_summary():
    data = [
        {'amount': 1000, 'category':'Salary','type':'income','date':'2026-01-05'},
        {'amount': 200, 'category':'Food','type':'expense','date':'2026-01-06'}
    ]
    s = filter_and_summarize(data)
    assert s['balance'] == 800
