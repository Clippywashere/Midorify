"""Collection records, plus the data, input and menu functions every module shares."""
import csv
import json
import os
from datetime import datetime
from string import capwords

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = BASE if os.path.basename(BASE) == 'src' else os.path.join(BASE, 'src')
FOLDER = os.path.join(SRC, 'data')
RECORDS_FILE = os.path.join(FOLDER, 'midori_records.csv')
TRANSACTIONS_FILE = os.path.join(FOLDER, 'recycling.json')

# field name in the code -> column name in the CSV file and on screen
FIELDS = {
    'record_id': 'Record ID',
    'area': 'Area Name',
    'waste_type': 'Waste Type',
    'quantity': 'Quantity (kg)',
    'date': 'Collection Date',
    'status': 'Status',
}
RECYCLABLE_TYPES = ('Plastic', 'Paper', 'Metal', 'Glass', 'Organic')
WASTE_TYPES = RECYCLABLE_TYPES + ('Other',)
STATUSES = ('Collected', 'Pending')


# ---------- data ----------

def load_records():
    """Return the collection records as dictionaries."""
    if not os.path.exists(RECORDS_FILE):
        return []
    with open(RECORDS_FILE, 'r', newline='') as f:
        reader = csv.reader(f)
        next(reader, None)  # skip header
        records = [dict(zip(FIELDS, row)) for row in reader if row]
    for record in records:
        record['area'] = capwords(record['area'])
        record['quantity'] = float(record['quantity'])
    return records


def save_records(records):
    with open(RECORDS_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(FIELDS.values())
        writer.writerows([record[field] for field in FIELDS] for record in records)


def load_recycling():
    """Return the contents of recycling.json: recyclable records and transactions."""
    data = {}
    if os.path.exists(TRANSACTIONS_FILE):
        with open(TRANSACTIONS_FILE, 'r', encoding='utf-8-sig') as f:
            data = json.loads(f.read().strip() or '{}')
    if isinstance(data, list):  # older files held only the list of transactions
        data = {'transactions': data}
    return {'recyclable': data.get('recyclable', []),
            'transactions': data.get('transactions', [])}


def save_recycling(data):
    os.makedirs(FOLDER, exist_ok=True)
    with open(TRANSACTIONS_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)


def load_transactions():
    return load_recycling()['transactions']


def save_transactions(transactions):
    data = load_recycling()
    data['transactions'] = transactions
    save_recycling(data)


def total_by(items, key, value='quantity'):
    """Add up one field of the items, grouped by another field."""
    totals = {}
    for item in items:
        totals[item[key]] = totals.get(item[key], 0) + item[value]
    return totals


def transaction_problem(records, transactions):
    """Say why the recycling transactions do not fit the records, or return None."""
    by_id = {record['record_id']: record for record in records}
    used = {}
    for t in transactions:
        record_id = t['record_id']
        if record_id not in by_id:
            return "No collection record " + record_id
        record = by_id[record_id]
        if record['status'] != 'Collected':
            return record_id + " has not been collected yet."
        if record['waste_type'] != t['material']:
            return record_id + " has a different waste type."
        if to_date(t['date']) < to_date(record['date']):
            return "Recycling date is before the collection date."
        used[record_id] = used.get(record_id, 0) + t['quantity_recycled']
        if round(used[record_id], 2) > record['quantity']:
            return "Recycled quantity is more than was collected."
    return None


# ---------- input ----------

def to_date(text):
    """Turn DD-MM-YYYY into a date. Return None if it is not a real date."""
    try:
        date = datetime.strptime(text, "%d-%m-%Y")
    except ValueError:
        return None
    if len(text) == 10 and 2000 <= date.year <= 2100:
        return date
    return None


def valid_id(text):
    return text.startswith('C') and len(text) >= 4 and text[1:].isdigit()


def ask_count(prompt):
    while True:
        text = input(prompt).strip()
        if text.isdecimal() and int(text) > 0:
            return int(text)
        print("Enter a whole number above 0.")


def ask_quantity(prompt="Quantity (kg): "):
    while True:
        try:
            quantity = round(float(input(prompt)), 2)
            if 0 < quantity < 1000000:
                return quantity
        except ValueError:
            pass
        print("Enter a quantity above 0, such as 12.5.")


def ask_date(prompt="Collection Date (DD-MM-YYYY): "):
    while True:
        text = input(prompt).strip()
        if to_date(text):
            return text
        print("Enter a real date as DD-MM-YYYY.")


def ask_area():
    while True:
        area = capwords(input("Area Name: "))
        if 2 <= len(area) <= 40 and area.replace(' ', '').isalnum() and not area.isdigit():
            return area
        print("Use 2 to 40 letters, numbers or spaces.")


def ask_type():
    while True:
        waste_type = input("Waste Type: ").strip().title()
        if waste_type in WASTE_TYPES:
            return waste_type
        print("Enter Plastic, Paper, Metal, Glass, Organic or Other.")


def ask_status():
    while True:
        status = input("Status (Collected/Pending): ").strip().title()
        if status in STATUSES:
            return status
        print("Enter Collected or Pending.")


# ---------- menus and display ----------

def ask_choice(labels):
    """Show numbered options. Return the number chosen, or None if it is invalid."""
    for number, label in enumerate(labels, 1):
        print(f"{number}. {label}")
    choice = input("Enter choice: ").strip()
    if choice in [str(number) for number in range(1, len(labels) + 1)]:
        return int(choice)
    print("Invalid choice.")
    return None


def run_menu(title, options, last="Back"):
    """Repeat a menu of (label, function) pairs until the last option is chosen."""
    labels = [label for label, _ in options] + [last]
    while True:
        print(f"\n{title}")
        choice = ask_choice(labels)
        if choice == len(labels):
            break
        if choice:
            options[choice - 1][1]()


def show(records):
    if not records:
        print("No records found.")
        return
    width = max([20] + [len(record['area']) for record in records])
    layout = "{record_id:<10} {area:<{width}} {waste_type:<15} {quantity:<14} {date:<16} {status}"
    for record in [FIELDS] + records:
        print(layout.format(width=width, **record))


# ---------- collection menu ----------

def add_records():
    records = load_records()
    for number in range(1, ask_count("Enter number of records: ") + 1):
        print(f"\nRecord {number}")
        record_id = input("Record ID (like C001): ").strip().upper()
        while not valid_id(record_id) or any(r['record_id'] == record_id for r in records):
            record_id = input("Use a new ID like C001: ").strip().upper()
        records.append({
            'record_id': record_id,
            'area': ask_area(),
            'waste_type': ask_type(),
            'quantity': ask_quantity(),
            'date': ask_date(),
            'status': ask_status(),
        })
        save_records(records)
    print("Records added.")


def display_records():
    show(load_records())


def search_records():
    print("Search by:")
    choice = ask_choice(["Record ID", "Area"])
    if not choice:
        return
    field = 'record_id' if choice == 1 else 'area'
    value = input("Enter value to search: ").strip().lower()
    show([record for record in load_records() if record[field].lower() == value])


def update_record():
    records = load_records()
    record_id = input("Enter Record ID to update: ").strip().upper()
    for record in records:
        if record['record_id'] == record_id:
            changes = [('area', ask_area), ('waste_type', ask_type), ('quantity', ask_quantity),
                       ('date', ask_date), ('status', ask_status)]
            print("What do you want to change?")
            choice = ask_choice([FIELDS[field] for field, _ in changes])
            if not choice:
                return
            field, ask = changes[choice - 1]
            record[field] = ask()
            problem = transaction_problem(records, load_transactions())
            if problem:
                print("Not updated:", problem)
                return
            save_records(records)
            print("Record updated.")
            return
    print("Record not found.")


def show_pending():
    pending = [record for record in load_records() if record['status'] == 'Pending']
    if not pending:
        print("No pending collections.")
        return
    print("Areas with pending collection:")
    for area in sorted({record['area'] for record in pending}):
        print("-", area)
    print()
    show(pending)


def show_by_type():
    records = load_records()
    if not records:
        print("No records found.")
        return
    for waste_type, total in total_by(records, 'waste_type').items():
        print(f"\nWaste Type: {waste_type} (Total: {total:.2f} kg)")
        show([record for record in records if record['waste_type'] == waste_type])


def main():
    run_menu("WASTE COLLECTION MANAGEMENT", [
        ("Add records", add_records),
        ("Display records", display_records),
        ("Search records", search_records),
        ("Update a record", update_record),
        ("Pending areas", show_pending),
        ("Type-wise details", show_by_type),
    ])


if __name__ == '__main__':
    main()
