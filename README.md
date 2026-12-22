# personal-finance-tracker
Personal Finance Tracker in Python - Parses 65,000+ CSV/JSON transactions, filters invalid data, groups by category & month, and generates a summary audit with timings.

## Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python generate_data.py
python main.py
pytest tests/ -v
